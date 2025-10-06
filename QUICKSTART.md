# 🚀 Quick Start Guide

## Getting Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open Your Browser
Navigate to: **http://127.0.0.1:5000/**

---

## Testing the Application

Run the test script to verify everything is working:
```bash
python test_app.py
```

---

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, you can change it in `app.py`:
```python
app.run(debug=True, host='127.0.0.1', port=5001, use_reloader=False)
```

### Module Not Found Error
Make sure you've installed the dependencies:
```bash
pip install Flask==3.0.0 Jinja2==3.1.2 Werkzeug==3.0.1
```

### Database Issues
Delete the `books.db` file and restart the application. It will be recreated automatically.

---

## Features to Try

1. **Add a Book**
   - Click "Add Book" in the navbar
   - Fill in the form with your favorite book
   - Submit and see it in the list

2. **View All Books**
   - Click "View All Books"
   - Use the search bar to filter books
   - Try the genre and rating filters

3. **Get Recommendations**
   - Click "Recommendations"
   - See highly-rated books (4+ stars)
   - Browse books by genre

4. **Delete a Book**
   - Go to "View All Books"
   - Click the "Delete" button
   - Confirm in the modal

---

## Project Structure

```
FullStackProject/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── test_app.py            # Test script
├── books.db               # SQLite database (auto-created)
├── static/
│   ├── css/
│   │   └── style.css      # Custom styles
│   └── js/
│       └── script.js      # JavaScript functionality
└── templates/
    ├── base.html          # Base template
    ├── home.html          # Home page
    ├── add_book.html      # Add book form
    ├── view_books.html    # Book list
    └── recommend.html     # Recommendations
```

---

## Next Steps

- Add more books to build your library
- Explore the search and filter features
- Check out the recommendations page
- Customize the CSS in `static/css/style.css`
- Add new features (see README.md for ideas)

---

**Happy Reading! 📚**
