"""
Skills Database - Skill categories and job role requirements
Central source of truth for skill definitions and job role requirements
"""

# Comprehensive skill database organized by category
SKILLS_DATABASE = {
    'Programming Languages': [
        'Python', 'Java', 'C++', 'JavaScript', 'TypeScript', 'Go', 'Rust', 'C#', 'C'
    ],
    'Web Development': [
        'HTML', 'CSS', 'React', 'Node.js', 'Flask', 'Django', 'REST API', 
        'Vue', 'Angular', 'Express', 'FastAPI'
    ],
    'Data & Machine Learning': [
        'SQL', 'NumPy', 'Pandas', 'Scikit-learn', 'TensorFlow', 'PyTorch',
        'Machine Learning', 'Deep Learning', 'NLP', 'Statistics', 'Data Analysis'
    ],
    'CS Fundamentals': [
        'Data Structures', 'Algorithms', 'DSA', 'OOP', 'System Design',
        'OS', 'DBMS', 'Computer Networks', 'Database Design'
    ],
    'Tools & DevOps': [
        'Git', 'GitHub', 'Docker', 'Linux', 'AWS', 'CI/CD', 'Kubernetes',
        'Jenkins', 'GitLab', 'Bash', 'Shell'
    ],
    'Soft Skills': [
        'Communication', 'Leadership', 'Teamwork', 'Problem Solving',
        'Project Management', 'Attention to Detail'
    ]
}

# Flattened list of all skills for quick lookup
ALL_SKILLS = []
for category_skills in SKILLS_DATABASE.values():
    ALL_SKILLS.extend(category_skills)

# Job role definitions with required skills and descriptions
JOB_ROLES = {
    'Software Engineer': {
        'description': 'Full-stack software development',
        'required_skills': [
            'Python', 'Java', 'Data Structures', 'Algorithms', 'OOP',
            'SQL', 'Git', 'System Design', 'REST API'
        ]
    },
    'Data Scientist': {
        'description': 'Data analysis and ML model development',
        'required_skills': [
            'Python', 'SQL', 'Pandas', 'NumPy', 'Machine Learning',
            'Statistics', 'Scikit-learn', 'Data Analysis'
        ]
    },
    'Frontend Developer': {
        'description': 'Web UI and user experience development',
        'required_skills': [
            'HTML', 'CSS', 'JavaScript', 'React', 'Git',
            'REST API', 'Problem Solving'
        ]
    },
    'Backend Developer': {
        'description': 'Server-side application development',
        'required_skills': [
            'Python', 'Java', 'Node.js', 'SQL', 'REST API',
            'Docker', 'System Design', 'Algorithms'
        ]
    },
    'DevOps Engineer': {
        'description': 'Infrastructure and deployment automation',
        'required_skills': [
            'Docker', 'Kubernetes', 'Linux', 'AWS', 'CI/CD',
            'Git', 'Bash', 'System Design'
        ]
    }
}

# Skill to suggestion mapping - provides actionable improvement suggestions
SKILL_SUGGESTIONS = {
    'Python': 'Showcase Python projects on GitHub with clean, documented code.',
    'Java': 'Highlight Java-based projects or contribute to open-source Java libraries.',
    'JavaScript': 'Build and share JavaScript projects; contribute to JS ecosystem.',
    'C++': 'Demonstrate low-level programming with system projects or competitive programming.',
    'Go': 'Contribute to Go projects or build microservices with Go.',
    'Rust': 'Showcase systems programming projects using Rust.',
    'Data Structures': 'Solve DSA problems on LeetCode/CodeChef; mention algorithmic approach in projects.',
    'Algorithms': 'Include algorithmic complexity analysis (Big-O) in project documentation.',
    'DSA': 'Demonstrate strong problem-solving with LeetCode/competitive programming experience.',
    'OOP': 'Highlight design patterns and SOLID principles in project code.',
    'System Design': 'Study system design; document architecture decisions in projects.',
    'SQL': 'Include database schema design and complex queries in portfolio.',
    'NumPy': 'Build numerical computing projects; process datasets with NumPy.',
    'Pandas': 'Showcase data wrangling and analysis with Pandas in real projects.',
    'Scikit-learn': 'Build ML classification/regression models using Scikit-learn.',
    'TensorFlow': 'Create deep learning models; share Jupyter notebooks on GitHub.',
    'PyTorch': 'Build neural networks and publish experiments using PyTorch.',
    'Machine Learning': 'Complete ML projects with proper train/test/validation splits.',
    'Deep Learning': 'Implement or fine-tune deep learning models (CNN, RNN, Transformers).',
    'NLP': 'Build NLP projects: sentiment analysis, chatbots, text classification.',
    'Docker': 'Containerize projects; include Dockerfile in GitHub repositories.',
    'Kubernetes': 'Deploy containerized applications using Kubernetes.',
    'Git': 'Maintain clean git history; write descriptive commit messages.',
    'GitHub': 'Build public portfolio on GitHub with well-documented repositories.',
    'AWS': 'Deploy projects on AWS; list specific services (EC2, S3, Lambda, RDS).',
    'CI/CD': 'Set up automated testing and deployment pipelines.',
    'REST API': 'Build and document RESTful APIs; demonstrate proper HTTP practices.',
    'React': 'Create interactive React applications; show state management skills.',
    'Node.js': 'Build backend services with Node.js and Express.',
    'Flask': 'Create Flask web apps with proper project structure.',
    'Django': 'Build full-featured web applications using Django.',
    'HTML': 'Write semantic HTML; showcase responsive web design.',
    'CSS': 'Master CSS Grid/Flexbox; create responsive layouts.',
    'Linux': 'Demonstrate Linux proficiency: shell scripting, system administration.',
    'DBMS': 'Design and optimize database schemas and queries.',
    'Computer Networks': 'Explain networking concepts; build networked applications.',
    'Statistics': 'Use statistical methods for data analysis and hypothesis testing.',
    'Leadership': 'Lead team projects; mention mentorship or leadership roles.',
    'Communication': 'Write clear documentation; present technical ideas effectively.',
    'Teamwork': 'Highlight collaboration on team projects and contributions.',
}

def get_suggestions_for_missing_skills(missing_skills, max_suggestions=3):
    """
    Generate actionable suggestions based on missing skills
    
    Args:
        missing_skills: List of skill names not found in resume
        max_suggestions: Maximum number of suggestions to return (default: 3)
    
    Returns:
        List of suggestion strings, prioritizing most impactful missing skills
    """
    suggestions = []
    
    # Map missing skills to their suggestions
    for skill in missing_skills[:max_suggestions]:
        if skill in SKILL_SUGGESTIONS:
            suggestions.append(SKILL_SUGGESTIONS[skill])
    
    return suggestions
