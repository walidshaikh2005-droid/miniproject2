"""
Smart Resume Analyzer - Flask Application
Main entry point for the resume analysis web app
"""

import os
from flask import Flask, render_template, request, session, redirect, url_for, flash
from werkzeug.utils import secure_filename
from project.analyzer import analyze_resume
from project.skills_db import JOB_ROLES
import secrets

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.secret_key = secrets.token_hex(32)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'pdf'}

def allowed_file(filename):
    """Check if uploaded file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.before_request
def create_upload_folder():
    """Ensure upload folder exists"""
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])

@app.route('/')
def index():
    """
    Upload page - renders form for PDF resume submission
    Returns: Rendered index.html with available job roles
    """
    # Pass available job roles to frontend for dropdown
    return render_template('index.html', job_roles=list(JOB_ROLES.keys()))

@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Analyze endpoint - processes uploaded PDF and selected job role
    Extracts skills from resume, matches against job requirements
    
    Form data:
    - file: PDF file object
    - job_role: Selected job role (string key from JOB_ROLES)
    
    Returns:
    - On success: redirect to /result with analysis data in session
    - On error: redirect to / with flash message
    """
    
    # Validate form submission
    if 'file' not in request.files:
        flash('No file selected. Please upload a PDF resume.', 'error')
        return redirect(url_for('index'))
    
    file = request.files['file']
    job_role = request.form.get('job_role', '').strip()
    
    # Validate file
    if file.filename == '':
        flash('No file selected. Please upload a PDF resume.', 'error')
        return redirect(url_for('index'))
    
    if not allowed_file(file.filename):
        flash('Invalid file type. Please upload a PDF resume.', 'error')
        return redirect(url_for('index'))
    
    if not job_role or job_role not in JOB_ROLES:
        flash('Please select a valid job role.', 'error')
        return redirect(url_for('index'))
    
    try:
        # Save uploaded file temporarily
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Analyze resume against selected job role
        analysis_result = analyze_resume(filepath, job_role)
        
        # Clean up uploaded file
        if os.path.exists(filepath):
            os.remove(filepath)
        
        # Store result in session for display on result page
        session['analysis_result'] = analysis_result
        return redirect(url_for('result'))
        
    except ValueError as e:
        # Handle analysis-specific errors (empty PDF, password-protected, etc.)
        flash(f'Error analyzing resume: {str(e)}', 'error')
        return redirect(url_for('index'))
    except Exception as e:
        # Handle unexpected errors
        flash(f'An error occurred: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/result')
def result():
    """
    Results page - displays resume analysis with skills match, score, suggestions
    
    Requires analysis data in session (set by /analyze route)
    Returns: Rendered result.html with analysis data
    """
    
    # Ensure analysis was completed
    analysis_result = session.get('analysis_result')
    if not analysis_result:
        flash('No analysis data found. Please upload a resume first.', 'error')
        return redirect(url_for('index'))
    
    return render_template('result.html', result=analysis_result)

@app.route('/new')
def new_analysis():
    """Start a new analysis - clears session and returns to upload page"""
    session.pop('analysis_result', None)
    return redirect(url_for('index'))

@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error"""
    flash('File is too large. Maximum size is 16MB.', 'error')
    return redirect(url_for('index')), 413

if __name__ == '__main__':
    app.run(debug=True, port=5000)
