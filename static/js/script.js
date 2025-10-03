/**
 * Book Review & Recommendation Hub - JavaScript
 * Handles form validation, DOM manipulation, and interactive features
 */

$(document).ready(function() {
    
    // ========================================
    // Form Validation for Add Book Form
    // ========================================
    
    $('#addBookForm').on('submit', function(e) {
        let isValid = true;
        
        // Clear previous validation states
        $(this).find('.form-control, .form-select').removeClass('is-invalid is-valid');
        
        // Title validation
        const title = $('#title').val().trim();
        if (title === '') {
            $('#title').addClass('is-invalid');
            isValid = false;
        } else {
            $('#title').addClass('is-valid');
        }
        
        // Author validation
        const author = $('#author').val().trim();
        if (author === '') {
            $('#author').addClass('is-invalid');
            isValid = false;
        } else {
            $('#author').addClass('is-valid');
        }
        
        // Genre validation
        const genre = $('#genre').val();
        if (!genre) {
            $('#genre').addClass('is-invalid');
            isValid = false;
        } else {
            $('#genre').addClass('is-valid');
        }
        
        // Rating validation (1-5)
        const rating = $('#rating').val();
        if (!rating || rating < 1 || rating > 5) {
            $('#rating').addClass('is-invalid');
            isValid = false;
        } else {
            $('#rating').addClass('is-valid');
        }
        
        // Review validation (minimum 10 characters)
        const review = $('#review').val().trim();
        if (review === '' || review.length < 10) {
            $('#review').addClass('is-invalid');
            isValid = false;
        } else {
            $('#review').addClass('is-valid');
        }
        
        // Prevent form submission if validation fails
        if (!isValid) {
            e.preventDefault();
            
            // Show error message
            showAlert('Please fill in all required fields correctly.', 'danger');
            
            // Scroll to first invalid field
            const firstInvalid = $(this).find('.is-invalid').first();
            if (firstInvalid.length) {
                $('html, body').animate({
                    scrollTop: firstInvalid.offset().top - 100
                }, 500);
            }
        }
    });
    
    // Real-time validation feedback
    $('#addBookForm input, #addBookForm select, #addBookForm textarea').on('blur', function() {
        validateField($(this));
    });
    
    function validateField(field) {
        const value = field.val().trim();
        const fieldId = field.attr('id');
        
        field.removeClass('is-invalid is-valid');
        
        if (fieldId === 'title' || fieldId === 'author') {
            if (value !== '') {
                field.addClass('is-valid');
            } else {
                field.addClass('is-invalid');
            }
        } else if (fieldId === 'genre') {
            if (field.val()) {
                field.addClass('is-valid');
            } else {
                field.addClass('is-invalid');
            }
        } else if (fieldId === 'rating') {
            const rating = parseInt(value);
            if (rating >= 1 && rating <= 5) {
                field.addClass('is-valid');
            } else {
                field.addClass('is-invalid');
            }
        } else if (fieldId === 'review') {
            if (value.length >= 10) {
                field.addClass('is-valid');
            } else {
                field.addClass('is-invalid');
            }
        }
    }
    
    // ========================================
    // Search and Filter Functionality
    // ========================================
    
    // Search functionality for books table
    $('#searchInput').on('keyup', function() {
        filterTable();
    });
    
    // Genre filter
    $('#filterGenre').on('change', function() {
        filterTable();
    });
    
    // Rating filter
    $('#filterRating').on('change', function() {
        filterTable();
    });
    
    function filterTable() {
        const searchTerm = $('#searchInput').val().toLowerCase();
        const selectedGenre = $('#filterGenre').val();
        const selectedRating = $('#filterRating').val();
        
        let visibleCount = 0;
        
        $('#booksTable tbody tr').each(function() {
            const row = $(this);
            const title = row.find('td:eq(0)').text().toLowerCase();
            const author = row.find('td:eq(1)').text().toLowerCase();
            const genre = row.data('genre');
            const rating = row.data('rating').toString();
            
            // Check if row matches all filters
            const matchesSearch = title.includes(searchTerm) || 
                                 author.includes(searchTerm) || 
                                 genre.toLowerCase().includes(searchTerm);
            const matchesGenre = !selectedGenre || genre === selectedGenre;
            const matchesRating = !selectedRating || rating === selectedRating;
            
            if (matchesSearch && matchesGenre && matchesRating) {
                row.show();
                visibleCount++;
            } else {
                row.hide();
            }
        });
        
        // Show/hide "no results" message
        if (visibleCount === 0) {
            $('#noResults').fadeIn();
        } else {
            $('#noResults').fadeOut();
        }
    }
    
    // ========================================
    // Delete Confirmation Modal
    // ========================================
    
    $('.delete-btn').on('click', function() {
        const bookId = $(this).data('book-id');
        const bookTitle = $(this).data('book-title');
        
        // Set the book title in the modal
        $('#deleteBookTitle').text(bookTitle);
        
        // Set the form action to the delete URL
        $('#deleteForm').attr('action', '/delete/' + bookId);
        
        // Show the modal
        const deleteModal = new bootstrap.Modal(document.getElementById('deleteModal'));
        deleteModal.show();
    });
    
    // ========================================
    // Flash Message Auto-dismiss
    // ========================================
    
    setTimeout(function() {
        $('.flash-message').fadeOut('slow', function() {
            $(this).remove();
        });
    }, 5000);
    
    // ========================================
    // Helper Functions
    // ========================================
    
    function showAlert(message, type) {
        const alertHtml = `
            <div class="alert alert-${type} alert-dismissible fade show flash-message" role="alert">
                ${message}
                <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
            </div>
        `;
        
        // Insert alert at the top of the container
        $('.container').first().prepend(alertHtml);
        
        // Auto-dismiss after 5 seconds
        setTimeout(function() {
            $('.flash-message').fadeOut('slow', function() {
                $(this).remove();
            });
        }, 5000);
    }
    
    // ========================================
    // Smooth Scroll for Navigation
    // ========================================
    
    $('a[href^="#"]').on('click', function(e) {
        e.preventDefault();
        const target = $(this.getAttribute('href'));
        if (target.length) {
            $('html, body').stop().animate({
                scrollTop: target.offset().top - 70
            }, 1000);
        }
    });
    
    // ========================================
    // Tooltip Initialization (if needed)
    // ========================================
    
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // ========================================
    // Character Counter for Review Textarea
    // ========================================
    
    $('#review').on('input', function() {
        const charCount = $(this).val().length;
        $('#charCount').text(charCount);
        
        // Change color based on minimum requirement
        if (charCount < 10) {
            $('#charCount').css('color', '#dc3545'); // Red
        } else {
            $('#charCount').css('color', '#198754'); // Green
        }
    });
    
    // ========================================
    // Animate Cards on Scroll (Optional)
    // ========================================
    
    function animateOnScroll() {
        $('.card').each(function() {
            const elementTop = $(this).offset().top;
            const elementBottom = elementTop + $(this).outerHeight();
            const viewportTop = $(window).scrollTop();
            const viewportBottom = viewportTop + $(window).height();
            
            if (elementBottom > viewportTop && elementTop < viewportBottom) {
                $(this).addClass('animate-in');
            }
        });
    }
    
    // Run on scroll
    $(window).on('scroll', animateOnScroll);
    
    // Run on page load
    animateOnScroll();
    
});

// ========================================
// Console Welcome Message
// ========================================

console.log('%c📚 Book Review & Recommendation Hub', 'color: #0d6efd; font-size: 20px; font-weight: bold;');
console.log('%cBuilt with Flask, Bootstrap 5, and jQuery', 'color: #6c757d; font-size: 12px;');
