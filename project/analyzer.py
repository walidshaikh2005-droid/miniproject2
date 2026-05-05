"""
Resume Analyzer - PDF extraction and skill matching engine
Extracts text from PDFs and matches skills against job role requirements
Uses keyword matching (case-insensitive) for efficient, interpretable skill detection
"""

import re
import PyPDF2
from project.skills_db import ALL_SKILLS, JOB_ROLES, get_suggestions_for_missing_skills

def extract_text_from_pdf(filepath):
    """
    Extract text content from PDF file
    Handles: standard PDFs, empty PDFs, password-protected PDFs, image-only PDFs
    
    Args:
        filepath: Path to PDF file
    
    Returns:
        Extracted text string (cleaned)
    
    Raises:
        ValueError: If PDF is empty, password-protected, or cannot be read
    """
    try:
        with open(filepath, 'rb') as pdf_file:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            # Check for encryption/password protection
            if pdf_reader.is_encrypted:
                raise ValueError('PDF is password-protected. Please use an unencrypted resume.')
            
            # Check if PDF has pages
            if len(pdf_reader.pages) == 0:
                raise ValueError('PDF appears to be empty. Please upload a valid resume.')
            
            # Extract text from all pages
            text = ''
            for page in pdf_reader.pages:
                try:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + '\n'
                except Exception as e:
                    print(f'Warning: Could not extract text from a page: {e}')
                    continue
            
            # Check if any text was extracted
            if not text or len(text.strip()) < 10:
                raise ValueError('Could not extract text from PDF. Ensure resume is not image-based.')
            
            return text
            
    except PyPDF2.PdfReadError as e:
        raise ValueError(f'PDF is corrupted or invalid: {str(e)}')
    except Exception as e:
        raise ValueError(f'Error reading PDF: {str(e)}')

def clean_text(text):
    """
    Clean extracted text: remove extra whitespace, normalize case
    
    Args:
        text: Raw text string
    
    Returns:
        Cleaned text (lowercase, normalized whitespace)
    """
    # Convert to lowercase for case-insensitive matching
    text = text.lower()
    
    # Remove multiple consecutive whitespace/newlines
    text = re.sub(r'\s+', ' ', text)
    
    # Remove special characters but keep alphanumeric and common separators
    text = re.sub(r'[^\w\s\-\+\#]', ' ', text)
    
    return text.strip()

def detect_skills(resume_text):
    """
    Detect skills in resume text using case-insensitive keyword matching
    
    WHY KEYWORD MATCHING (instead of ML):
    - Speed: Instant results, no model loading or inference
    - Interpretability: Clear why each skill was detected
    - No training data needed: Works out-of-the-box
    - Deterministic: Same resume always gives same result
    
    IMPROVEMENTS FOR v2:
    - Use word embeddings (FastText/Word2Vec) for semantic similarity
    - Implement cosine similarity threshold to catch variants
    - Train on actual job descriptions + resumes
    - Use spaCy NER for entity recognition + skill extraction
    
    NLP PIPELINE (using spaCy):
    - Tokenization: Split text into words/tokens
    - POS tagging: Label parts of speech (noun, verb, adj)
    - NER: Named Entity Recognition - identify organizations, tech terms
    - Lemmatization: Reduce words to base form (running → run)
    - Dependency parsing: Understand word relationships
    
    REAL-WORLD USE:
    - Applicant Tracking Systems (ATS) use similar keyword matching
    - Large enterprises scan resumes for required skills
    - Some systems combine keywords + semantic search + ML ranking
    
    Args:
        resume_text: Cleaned resume text string
    
    Returns:
        List of detected skill names (original casing from SKILLS_DATABASE)
    """
    resume_text_lower = resume_text.lower()
    found_skills = set()
    
    # Check each skill in database
    for skill in ALL_SKILLS:
        skill_lower = skill.lower()
        
        # Use word boundary matching to avoid partial matches
        # e.g., "Python" matches "Python" but not "Pythonic"
        pattern = r'\b' + re.escape(skill_lower) + r'\b'
        
        if re.search(pattern, resume_text_lower):
            found_skills.add(skill)
    
    return sorted(list(found_skills))

def calculate_match_score(found_skills, required_skills):
    """
    Calculate job role match score as percentage
    
    Match Score = (number of matched required skills / total required skills) * 100
    
    Args:
        found_skills: List of detected skills from resume
        required_skills: List of required skills for job role
    
    Returns:
        Integer percentage (0-100) rounded to nearest integer
    """
    if not required_skills:
        return 0
    
    matched_count = sum(1 for skill in required_skills if skill in found_skills)
    score = (matched_count / len(required_skills)) * 100
    
    return round(score)

def get_missing_skills(found_skills, required_skills):
    """
    Determine which required skills are missing from resume
    
    Args:
        found_skills: List of detected skills
        required_skills: List of required skills for role
    
    Returns:
        List of missing skill names
    """
    return [skill for skill in required_skills if skill not in found_skills]

def analyze_resume(filepath, job_role):
    """
    Complete resume analysis pipeline:
    1. Extract text from PDF
    2. Clean and normalize text
    3. Detect skills in resume
    4. Match against job role requirements
    5. Calculate score and generate suggestions
    
    Args:
        filepath: Path to uploaded PDF resume
        job_role: Selected job role (key from JOB_ROLES dict)
    
    Returns:
        Dictionary with analysis results:
        {
            'job_role': str,
            'match_score': int (0-100),
            'found_skills': list of str,
            'missing_skills': list of str,
            'all_found_skills': list of str (all skills found, not just required),
            'suggestions': list of str,
            'role_description': str,
            'required_skills': list of str
        }
    
    Raises:
        ValueError: If PDF cannot be processed or job_role is invalid
    """
    
    # Validate job role
    if job_role not in JOB_ROLES:
        raise ValueError(f'Invalid job role: {job_role}')
    
    # Extract and clean resume text
    raw_text = extract_text_from_pdf(filepath)
    cleaned_text = clean_text(raw_text)
    
    # Detect all skills in resume
    all_found_skills = detect_skills(cleaned_text)
    
    # Get required skills for selected role
    role_data = JOB_ROLES[job_role]
    required_skills = role_data['required_skills']
    
    # Find which required skills are present
    found_required_skills = [skill for skill in all_found_skills if skill in required_skills]
    
    # Find missing skills
    missing_skills = get_missing_skills(all_found_skills, required_skills)
    
    # Calculate match score
    match_score = calculate_match_score(all_found_skills, required_skills)
    
    # Generate improvement suggestions based on missing required skills
    missing_required = get_missing_skills(all_found_skills, required_skills)
    suggestions = get_suggestions_for_missing_skills(missing_required)
    
    # Add generic suggestion for high scores
    if match_score > 80 and not suggestions:
        suggestions.append('Great resume! Consider adding a portfolio link or GitHub profile.')
    
    return {
        'job_role': job_role,
        'match_score': match_score,
        'found_skills': found_required_skills,  # Required skills found
        'missing_skills': missing_required,      # Required skills not found
        'all_found_skills': all_found_skills,    # All skills found (for info)
        'suggestions': suggestions,
        'role_description': role_data['description'],
        'required_skills': required_skills
    }
