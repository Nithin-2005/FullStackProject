"""
Add Sample Data to the Book Review Hub
Run this script to populate the database with sample books for testing
"""

import sqlite3

# Sample books data
SAMPLE_BOOKS = [
    {
        'title': 'To Kill a Mockingbird',
        'author': 'Harper Lee',
        'genre': 'Fiction',
        'rating': 5,
        'review': 'A timeless classic that explores themes of racial injustice and moral growth. The story is told through the eyes of Scout Finch, making it both touching and powerful.'
    },
    {
        'title': '1984',
        'author': 'George Orwell',
        'genre': 'Science Fiction',
        'rating': 5,
        'review': 'A dystopian masterpiece that remains eerily relevant today. Orwell\'s vision of a totalitarian future is both terrifying and thought-provoking.'
    },
    {
        'title': 'The Great Gatsby',
        'author': 'F. Scott Fitzgerald',
        'genre': 'Fiction',
        'rating': 4,
        'review': 'A brilliant portrayal of the American Dream and its disillusionment. Fitzgerald\'s prose is elegant and the story is captivating.'
    },
    {
        'title': 'Pride and Prejudice',
        'author': 'Jane Austen',
        'genre': 'Romance',
        'rating': 5,
        'review': 'A witty and romantic novel that has stood the test of time. Elizabeth Bennet is one of literature\'s most beloved heroines.'
    },
    {
        'title': 'The Hobbit',
        'author': 'J.R.R. Tolkien',
        'genre': 'Fantasy',
        'rating': 5,
        'review': 'An enchanting adventure that takes you to Middle-earth. Perfect for readers of all ages with its rich world-building and memorable characters.'
    },
    {
        'title': 'Sapiens',
        'author': 'Yuval Noah Harari',
        'genre': 'Non-Fiction',
        'rating': 4,
        'review': 'A fascinating exploration of human history from the Stone Age to the modern era. Harari presents complex ideas in an accessible way.'
    },
    {
        'title': 'The Da Vinci Code',
        'author': 'Dan Brown',
        'genre': 'Mystery',
        'rating': 4,
        'review': 'A thrilling page-turner with clever puzzles and historical intrigue. Perfect for fans of mystery and adventure.'
    },
    {
        'title': 'Atomic Habits',
        'author': 'James Clear',
        'genre': 'Self-Help',
        'rating': 5,
        'review': 'Practical and actionable advice on building good habits and breaking bad ones. This book has genuinely changed how I approach personal development.'
    },
    {
        'title': 'The Shining',
        'author': 'Stephen King',
        'genre': 'Horror',
        'rating': 4,
        'review': 'A masterclass in psychological horror. King creates an atmosphere of dread that stays with you long after you finish reading.'
    },
    {
        'title': 'Educated',
        'author': 'Tara Westover',
        'genre': 'Biography',
        'rating': 5,
        'review': 'An inspiring memoir about the transformative power of education. Westover\'s journey from a survivalist family to Cambridge is remarkable.'
    },
    {
        'title': 'The Alchemist',
        'author': 'Paulo Coelho',
        'genre': 'Fiction',
        'rating': 4,
        'review': 'A philosophical tale about following your dreams. Simple yet profound, this book offers wisdom about life and destiny.'
    },
    {
        'title': 'Gone Girl',
        'author': 'Gillian Flynn',
        'genre': 'Thriller',
        'rating': 4,
        'review': 'A twisted psychological thriller with unreliable narrators and shocking twists. Keeps you guessing until the very end.'
    },
]

def add_sample_data():
    """Add sample books to the database"""
    try:
        conn = sqlite3.connect('books.db')
        cursor = conn.cursor()
        
        # Check if table exists and has data
        cursor.execute("SELECT COUNT(*) FROM books")
        count = cursor.fetchone()[0]
        
        if count > 0:
            print(f"Database already contains {count} book(s).")
            response = input("Do you want to add sample data anyway? (yes/no): ").lower()
            if response not in ['yes', 'y']:
                print("Operation cancelled.")
                conn.close()
                return
        
        # Insert sample books
        print("\nAdding sample books to the database...")
        for i, book in enumerate(SAMPLE_BOOKS, 1):
            cursor.execute(
                'INSERT INTO books (title, author, genre, rating, review) VALUES (?, ?, ?, ?, ?)',
                (book['title'], book['author'], book['genre'], book['rating'], book['review'])
            )
            print(f"  [{i}/{len(SAMPLE_BOOKS)}] Added: {book['title']} by {book['author']}")
        
        conn.commit()
        conn.close()
        
        print(f"\n[SUCCESS] Successfully added {len(SAMPLE_BOOKS)} sample books!")
        print("\nYou can now:")
        print("  1. Run 'python app.py' to start the application")
        print("  2. Visit http://127.0.0.1:5000/ to see the books")
        print("  3. Try the search, filter, and recommendation features")
        
    except sqlite3.Error as e:
        print(f"[ERROR] Database error: {e}")
    except Exception as e:
        print(f"[ERROR] An error occurred: {e}")

if __name__ == '__main__':
    print("=" * 60)
    print("Book Review Hub - Sample Data Loader")
    print("=" * 60)
    add_sample_data()
