/**
 * Smart Resume Analyzer - Frontend JavaScript
 * Handles drag-and-drop, form validation, and user interactions
 */

// ============================================
// Upload Zone - Drag and Drop
// ============================================

const uploadZone = document.getElementById('uploadZone');
const fileInput = document.getElementById('fileInput');
const fileDisplay = document.getElementById('fileDisplay');
const fileName = document.getElementById('fileName');
const fileRemove = document.getElementById('fileRemove');
const submitBtn = document.getElementById('submitBtn');
const uploadForm = document.getElementById('uploadForm');
const jobRole = document.getElementById('jobRole');

// Click to open file picker
if (uploadZone) {
    uploadZone.addEventListener('click', () => fileInput.click());

    // Drag over
    uploadZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        uploadZone.classList.add('active');
    });

    // Drag leave
    uploadZone.addEventListener('dragleave', () => {
        uploadZone.classList.remove('active');
    });

    // Drop
    uploadZone.addEventListener('drop', (e) => {
        e.preventDefault();
        uploadZone.classList.remove('active');
        handleFiles(e.dataTransfer.files);
    });
}

// File input change
if (fileInput) {
    fileInput.addEventListener('change', (e) => {
        handleFiles(e.target.files);
    });
}

/**
 * Handle file selection - validate and display
 * @param {FileList} files
 */
function handleFiles(files) {
    const file = files[0];

    if (!file) return;

    // Validate file type
    if (file.type !== 'application/pdf') {
        showError('Please select a PDF file');
        return;
    }

    // Validate file size (16MB)
    const maxSize = 16 * 1024 * 1024;
    if (file.size > maxSize) {
        showError('File is too large. Maximum size is 16MB');
        return;
    }

    // Display selected file
    displayFile(file);
}

/**
 * Display selected file in UI
 * @param {File} file
 */
function displayFile(file) {
    fileInput.value = '';

    // Create DataTransfer to set files safely
    const dataTransfer = new DataTransfer();
    dataTransfer.items.add(file);
    fileInput.files = dataTransfer.files;

    // Update UI
    uploadZone.style.display = 'none';
    if (fileDisplay) {
        fileDisplay.classList.add('active');
        if (fileName) {
            fileName.textContent = file.name;
        }
    }

    // Check if job role is selected and auto-submit
    if (jobRole && jobRole.value !== '') {
        triggerSubmission();
    } else {
        updateSubmitButton();
    }
}

/**
 * Remove selected file
 */
if (fileRemove) {
    fileRemove.addEventListener('click', () => {
        fileInput.value = '';
        if (fileDisplay) {
            fileDisplay.classList.remove('active');
        }
        uploadZone.style.display = 'block';
        updateSubmitButton();
    });
}

/**
 * Trigger form submission with UI feedback
 */
function triggerSubmission() {
    if (submitBtn) {
        const btnText = submitBtn.querySelector('.btn-text');
        const btnSpinner = submitBtn.querySelector('.btn-spinner');

        if (btnText && btnSpinner) {
            btnText.style.display = 'none';
            btnSpinner.style.display = 'inline-block';
        }

        submitBtn.disabled = true;
    }

    if (uploadForm) {
        uploadForm.submit();
    }
}

/**
 * Update submit button state
 */
function updateSubmitButton() {
    if (!submitBtn) return;
    
    const hasFile = fileInput && fileInput.files && fileInput.files.length > 0;
    const hasRole = jobRole && jobRole.value.trim() !== '';

    submitBtn.disabled = !(hasFile && hasRole);
}

// Update button when job role changes and auto-submit if file exists
if (jobRole) {
    jobRole.addEventListener('change', (e) => {
        updateSubmitButton();
        if (fileInput && fileInput.files && fileInput.files.length > 0 && e.target.value !== '') {
            triggerSubmission();
        }
    });
}

/**
 * Show error message
 * @param {string} message
 */
function showError(message) {
    // Clear previous errors
    const existingAlerts = document.querySelectorAll('.alert-error, .alert-error');
    existingAlerts.forEach(alert => alert.remove());

    // Create error alert
    const alertDiv = document.createElement('div');
    alertDiv.className = 'alert alert-error';
    alertDiv.innerHTML = `
        <span class="alert-icon">⚠️</span>
        <span>${message}</span>
    `;

    // Insert after card header
    const cardHeader = document.querySelector('.card-header');
    if (cardHeader) {
        cardHeader.insertAdjacentElement('afterend', alertDiv);
    }

    // Auto-remove after 5 seconds
    setTimeout(() => alertDiv.remove(), 5000);
}

// ============================================
// Form Submission
// ============================================

if (uploadForm) {
    uploadForm.addEventListener('submit', (e) => {
        // Show loading spinner
        const btnText = submitBtn.querySelector('.btn-text');
        const btnSpinner = submitBtn.querySelector('.btn-spinner');

        if (btnText && btnSpinner) {
            btnText.style.display = 'none';
            btnSpinner.style.display = 'inline-block';
        }

        if (submitBtn) {
            submitBtn.disabled = true;
        }
    });
}

// ============================================
// Initialize on Page Load
// ============================================

document.addEventListener('DOMContentLoaded', () => {
    updateSubmitButton();
});

// ============================================
// Utility Functions
// ============================================

/**
 * Format file size for display
 * @param {number} bytes
 * @returns {string}
 */
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    const k = 1024;
    const sizes = ['Bytes', 'KB', 'MB'];
    const i = Math.floor(Math.log(bytes) / Math.log(k));
    return Math.round((bytes / Math.pow(k, i)) * 100) / 100 + ' ' + sizes[i];
}

/**
 * Debounce function for performance
 * @param {Function} fn
 * @param {number} delay
 * @returns {Function}
 */
function debounce(fn, delay) {
    let timeoutId;
    return function (...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => fn(...args), delay);
    };
}

git config --global user.name "Your Name"
