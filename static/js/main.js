// Main JavaScript for Chemical Synthesis AI

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Add loading states to forms
    initializeFormLoading();
    
    // Add copy functionality
    initializeCopyFunctionality();
    
    // Add search suggestions
    initializeSearchSuggestions();
    
    // Add chemical equation validation
    initializeEquationValidation();
    
    // Add smooth scrolling
    initializeSmoothScrolling();
    
    // Add fade-in animations
    initializeAnimations();
});

// Form Loading States
function initializeFormLoading() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                const originalText = submitBtn.innerHTML;
                submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Chargement...';
                submitBtn.disabled = true;
                
                // Re-enable after 10 seconds as fallback
                setTimeout(() => {
                    submitBtn.innerHTML = originalText;
                    submitBtn.disabled = false;
                }, 10000);
            }
        });
    });
}

// Copy Functionality
function initializeCopyFunctionality() {
    // Copy buttons
    document.querySelectorAll('[data-copy]').forEach(button => {
        button.addEventListener('click', function() {
            const textToCopy = this.getAttribute('data-copy');
            copyToClipboard(textToCopy, this);
        });
    });
    
    // Copy on click for code elements
    document.querySelectorAll('code').forEach(code => {
        code.style.cursor = 'pointer';
        code.title = 'Cliquer pour copier';
        
        code.addEventListener('click', function() {
            copyToClipboard(this.textContent, this);
        });
    });
}

function copyToClipboard(text, element = null) {
    if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(() => {
            showCopySuccess(element);
        }).catch(() => {
            fallbackCopyTextToClipboard(text, element);
        });
    } else {
        fallbackCopyTextToClipboard(text, element);
    }
}

function fallbackCopyTextToClipboard(text, element) {
    const textArea = document.createElement("textarea");
    textArea.value = text;
    textArea.style.top = "0";
    textArea.style.left = "0";
    textArea.style.position = "fixed";
    textArea.style.opacity = "0";
    
    document.body.appendChild(textArea);
    textArea.focus();
    textArea.select();
    
    try {
        document.execCommand('copy');
        showCopySuccess(element);
    } catch (err) {
        console.error('Fallback: Oops, unable to copy', err);
        showCopyError(element);
    }
    
    document.body.removeChild(textArea);
}

function showCopySuccess(element) {
    if (element) {
        const originalText = element.innerHTML;
        const originalClasses = element.className;
        
        element.innerHTML = '<i class="fas fa-check me-1"></i>Copié !';
        element.className = element.className.replace(/btn-outline-\w+/, 'btn-success');
        
        setTimeout(() => {
            element.innerHTML = originalText;
            element.className = originalClasses;
        }, 2000);
    } else {
        showToast('Copié dans le presse-papiers !', 'success');
    }
}

function showCopyError(element) {
    if (element) {
        const originalText = element.innerHTML;
        element.innerHTML = '<i class="fas fa-times me-1"></i>Erreur';
        
        setTimeout(() => {
            element.innerHTML = originalText;
        }, 2000);
    } else {
        showToast('Erreur lors de la copie', 'error');
    }
}

// Search Suggestions
function initializeSearchSuggestions() {
    const searchInputs = document.querySelectorAll('input[name="query"], input[name="equation"]');
    
    searchInputs.forEach(input => {
        // Add autocomplete suggestions
        input.addEventListener('input', function() {
            const value = this.value.toLowerCase();
            if (value.length > 2) {
                showSuggestions(value, this);
            } else {
                hideSuggestions(this);
            }
        });
        
        // Hide suggestions when clicking outside
        document.addEventListener('click', function(e) {
            if (!input.contains(e.target)) {
                hideSuggestions(input);
            }
        });
    });
}

function showSuggestions(query, input) {
    const suggestions = getSuggestions(query);
    if (suggestions.length > 0) {
        let suggestionsHtml = '<div class="suggestions-dropdown">';
        suggestions.forEach(suggestion => {
            suggestionsHtml += `<div class="suggestion-item" onclick="selectSuggestion('${suggestion}', this)">${suggestion}</div>`;
        });
        suggestionsHtml += '</div>';
        
        // Remove existing suggestions
        hideSuggestions(input);
        
        // Add new suggestions
        input.parentNode.style.position = 'relative';
        input.parentNode.insertAdjacentHTML('beforeend', suggestionsHtml);
    }
}

function hideSuggestions(input) {
    const existing = input.parentNode.querySelector('.suggestions-dropdown');
    if (existing) {
        existing.remove();
    }
}

function selectSuggestion(suggestion, element) {
    const input = element.closest('.suggestions-dropdown').previousElementSibling;
    input.value = suggestion;
    hideSuggestions(input);
    input.focus();
}

function getSuggestions(query) {
    const allSuggestions = [
        'benzyl alcohol synthesis',
        'Grignard reaction',
        'Suzuki coupling',
        'aldehyde synthesis',
        'ketone synthesis',
        'ester synthesis',
        'amide synthesis',
        'ether synthesis',
        'alkene synthesis',
        'alkyne synthesis',
        'aromatic substitution',
        'nucleophilic substitution',
        'electrophilic substitution',
        'oxidation reactions',
        'reduction reactions',
        'R-Br + Mg → R-MgBr',
        'R-MgBr + R\'-CHO → R-CH(OH)-R\'',
        'Ar-X + Ar\'-B(OH)₂ → Ar-Ar\'',
        'R-CHO + NaBH₄ → R-CH₂OH',
        'R-CH=CH₂ + RCO₃H → R-CH-CH₂'
    ];
    
    return allSuggestions.filter(suggestion => 
        suggestion.toLowerCase().includes(query.toLowerCase())
    ).slice(0, 5);
}

// Chemical Equation Validation
function initializeEquationValidation() {
    const equationInputs = document.querySelectorAll('input[name="equation"]');
    
    equationInputs.forEach(input => {
        input.addEventListener('input', function() {
            validateEquation(this);
        });
    });
}

function validateEquation(input) {
    const equation = input.value;
    const isValid = /.*[→->].*/.test(equation);
    
    if (equation.length > 0) {
        if (isValid) {
            input.classList.remove('is-invalid');
            input.classList.add('is-valid');
            showValidationMessage(input, 'Équation valide', 'valid');
        } else {
            input.classList.remove('is-valid');
            input.classList.add('is-invalid');
            showValidationMessage(input, 'Utilisez → ou -> pour séparer réactifs et produits', 'invalid');
        }
    } else {
        input.classList.remove('is-valid', 'is-invalid');
        hideValidationMessage(input);
    }
}

function showValidationMessage(input, message, type) {
    hideValidationMessage(input);
    
    const div = document.createElement('div');
    div.className = `invalid-feedback ${type === 'valid' ? 'valid-feedback' : ''}`;
    div.textContent = message;
    
    input.parentNode.appendChild(div);
}

function hideValidationMessage(input) {
    const existing = input.parentNode.querySelector('.invalid-feedback, .valid-feedback');
    if (existing) {
        existing.remove();
    }
}

// Smooth Scrolling
function initializeSmoothScrolling() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Animations
function initializeAnimations() {
    // Fade in elements on scroll
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
            }
        });
    }, {
        threshold: 0.1
    });
    
    document.querySelectorAll('.card, .alert, .btn').forEach(el => {
        observer.observe(el);
    });
}

// Toast Notifications
function showToast(message, type = 'info') {
    const toastContainer = getOrCreateToastContainer();
    
    const toastId = 'toast-' + Date.now();
    const toastHtml = `
        <div class="toast" id="${toastId}" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="toast-header">
                <i class="fas fa-${getToastIcon(type)} me-2"></i>
                <strong class="me-auto">Chemical Synthesis AI</strong>
                <button type="button" class="btn-close" data-bs-dismiss="toast"></button>
            </div>
            <div class="toast-body">
                ${message}
            </div>
        </div>
    `;
    
    toastContainer.insertAdjacentHTML('beforeend', toastHtml);
    
    const toastElement = document.getElementById(toastId);
    const toast = new bootstrap.Toast(toastElement);
    toast.show();
    
    // Remove toast element after it's hidden
    toastElement.addEventListener('hidden.bs.toast', function() {
        this.remove();
    });
}

function getOrCreateToastContainer() {
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        container.className = 'toast-container position-fixed top-0 end-0 p-3';
        container.style.zIndex = '9999';
        document.body.appendChild(container);
    }
    return container;
}

function getToastIcon(type) {
    const icons = {
        'success': 'check-circle',
        'error': 'exclamation-triangle',
        'warning': 'exclamation-circle',
        'info': 'info-circle'
    };
    return icons[type] || 'info-circle';
}

// API Helper Functions
async function searchSynthesis(equation) {
    try {
        const response = await fetch('/api/synthesis', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ equation: equation })
        });
        
        if (!response.ok) {
            throw new Error('Erreur lors de la recherche');
        }
        
        return await response.json();
    } catch (error) {
        console.error('Erreur API:', error);
        showToast('Erreur lors de la recherche de synthèse', 'error');
        return null;
    }
}

// Utility Functions
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function throttle(func, limit) {
    let inThrottle;
    return function() {
        const args = arguments;
        const context = this;
        if (!inThrottle) {
            func.apply(context, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

// Export functions for global use
window.copyToClipboard = copyToClipboard;
window.showToast = showToast;
window.searchSynthesis = searchSynthesis;
