"""
Book Review & Recommendation Hub
A Flask web application for managing book reviews and getting recommendations
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

# Initialize Flask app
app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'  # Required for flash messages

# Database configuration
DATABASE = 'books.db'

def get_db_connection():
    """Create a database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Access columns by name
    return conn

def init_db():
    """Initialize the database with the books table"""
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            genre TEXT NOT NULL,
            rating INTEGER NOT NULL CHECK(rating >= 1 AND rating <= 5),
            review TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

@app.route('/')
def home():
    """Home page with welcome message and top recommendations"""
    conn = get_db_connection()
    # Get top 3 rated books for the home page
    top_books = conn.execute(
        'SELECT * FROM books WHERE rating >= 4 ORDER BY rating DESC, title ASC LIMIT 3'
    ).fetchall()
    conn.close()
    return render_template('home.html', top_books=top_books)

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    """Add a new book - GET shows form, POST handles submission"""
    if request.method == 'POST':
        # Get form data
        title = request.form.get('title', '').strip()
        author = request.form.get('author', '').strip()
        genre = request.form.get('genre', '').strip()
        rating = request.form.get('rating', '').strip()
        review = request.form.get('review', '').strip()
        
        # Server-side validation
        errors = []
        if not title:
            errors.append('Title is required')
        if not author:
            errors.append('Author is required')
        if not genre:
            errors.append('Genre is required')
        if not rating:
            errors.append('Rating is required')
        else:
            try:
                rating = int(rating)
                if rating < 1 or rating > 5:
                    errors.append('Rating must be between 1 and 5')
            except ValueError:
                errors.append('Rating must be a number')
        if not review:
            errors.append('Review is required')
        elif len(review) < 10:
            errors.append('Review must be at least 10 characters long')
        
        # If validation passes, insert into database
        if not errors:
            try:
                conn = get_db_connection()
                conn.execute(
                    'INSERT INTO books (title, author, genre, rating, review) VALUES (?, ?, ?, ?, ?)',
                    (title, author, genre, rating, review)
                )
                conn.commit()
                conn.close()
                flash('Book added successfully!', 'success')
                return redirect(url_for('view_books'))
            except Exception as e:
                flash(f'Error adding book: {str(e)}', 'danger')
        else:
            for error in errors:
                flash(error, 'danger')
    
    return render_template('add_book.html')

@app.route('/books')
def view_books():
    """Display all books in a table with search/filter functionality"""
    conn = get_db_connection()
    books = conn.execute('SELECT * FROM books ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('view_books.html', books=books)

@app.route('/delete/<int:book_id>', methods=['POST'])
def delete_book(book_id):
    """Delete a book by ID"""
    try:
        conn = get_db_connection()
        conn.execute('DELETE FROM books WHERE id = ?', (book_id,))
        conn.commit()
        conn.close()
        flash('Book deleted successfully!', 'success')
    except Exception as e:
        flash(f'Error deleting book: {str(e)}', 'danger')
    
    return redirect(url_for('view_books'))

@app.route('/recommend')
def recommend():
    """Show recommended books (rating > 4 or grouped by genre)"""
    conn = get_db_connection()
    
    # Get highly rated books (rating >= 4)
    top_rated = conn.execute(
        'SELECT * FROM books WHERE rating >= 4 ORDER BY rating DESC, title ASC'
    ).fetchall()
    
    # Get books grouped by genre
    genres = conn.execute(
        'SELECT DISTINCT genre FROM books ORDER BY genre'
    ).fetchall()
    
    genre_books = {}
    for genre_row in genres:
        genre = genre_row['genre']
        books = conn.execute(
            'SELECT * FROM books WHERE genre = ? ORDER BY rating DESC, title ASC',
            (genre,)
        ).fetchall()
        genre_books[genre] = books
    
    conn.close()
    return render_template('recommend.html', top_rated=top_rated, genre_books=genre_books)

# Run the application
if __name__ == '__main__':
    print("Starting Book Review & Recommendation Hub...")
    print("Visit: http://127.0.0.1:5000/")
    app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)
