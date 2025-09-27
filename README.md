# 📚 Book Review & Recommendation Hub

A modern, fully-functional Flask web application for managing book reviews and discovering personalized recommendations.

![Flask](https://img.shields.io/badge/Flask-3.0.0-blue)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.0-purple)
![jQuery](https://img.shields.io/badge/jQuery-3.7.1-blue)
![SQLite](https://img.shields.io/badge/SQLite-3-green)

## 📋 Project Description

The **Book Review & Recommendation Hub** is a beginner-friendly web application that allows users to:

- ✅ Add books they have read with detailed reviews
- ⭐ Rate books from 1 to 5 stars
- 📖 View all books in an organized table with search and filter functionality
- 🎯 Get personalized recommendations based on ratings and genres
- 🗑️ Delete books with confirmation modals
- 🎨 Enjoy a beautiful, responsive UI with smooth animations

## 🚀 Features

### Frontend Features
- **Semantic HTML5** structure with proper accessibility
- **Bootstrap 5** components (navbar, cards, forms, modals, tables)
- **Responsive design** that works on all devices
- **Dynamic search and filtering** for the book list
- **Form validation** with real-time feedback
- **Star rating visualization** for all books
- **Smooth animations** and fade-in effects
- **Confirmation modals** before deleting books

### Backend Features
- **Flask framework** with clean, modular code
- **SQLite database** for persistent data storage
- **RESTful routing** with proper HTTP methods
- **Jinja2 templating** for dynamic content
- **Server-side validation** for data integrity
- **Flash messages** for user feedback

## 🛠️ Technologies Used

### Backend
- **Python 3.x**
- **Flask 3.0.0** - Web framework
- **SQLite** - Database
- **Jinja2** - Template engine

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Custom styling
- **Bootstrap 5.3.0** - UI framework
- **JavaScript (ES6+)** - Interactive features
- **jQuery 3.7.1** - DOM manipulation

## 📁 Project Structure

```
FullStackProject/
│
├── static/
│   ├── css/
│   │   └── style.css          # Custom CSS styles
│   └── js/
│       └── script.js           # JavaScript functionality
│
├── templates/
│   ├── base.html               # Base template with navbar and footer
│   ├── home.html               # Home page with top recommendations
│   ├── add_book.html           # Form to add new books
│   ├── view_books.html         # Table view of all books
│   └── recommend.html          # Recommendations page
│
├── app.py                      # Flask application (main file)
├── requirements.txt            # Python dependencies
├── .gitignore                  # Git ignore file
├── README.md                   # This file
└── books.db                    # SQLite database (created on first run)
```

## 📦 Setup Instructions

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Git (optional, for version control)

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd FullStackProject
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open your browser**
   - Navigate to: `http://127.0.0.1:5000/`
   - The application should now be running!

## 🎯 Usage Guide

### Adding a Book
1. Click **"Add Book"** in the navigation bar
2. Fill in all required fields:
   - Title
   - Author
   - Genre (select from dropdown)
   - Rating (1-5)
   - Review (minimum 10 characters)
3. Click **"Add Book"** to save

### Viewing All Books
1. Click **"View All Books"** in the navigation bar
2. Use the search bar to find specific books
3. Filter by genre or rating using the dropdown menus
4. Click **"View"** to see the full review
5. Click **"Delete"** to remove a book (with confirmation)

### Getting Recommendations
1. Click **"Recommendations"** in the navigation bar
2. Browse **highly-rated books** (4+ stars)
3. Explore books **by genre**
4. Use the hide/show buttons to toggle sections

## 🗄️ Database Schema

The application uses SQLite with a single `books` table:

| Column | Type    | Description                    |
|--------|---------|--------------------------------|
| id     | INTEGER | Primary key (auto-increment)   |
| title  | TEXT    | Book title                     |
| author | TEXT    | Author name                    |
| genre  | TEXT    | Book genre                     |
| rating | INTEGER | Rating (1-5)                   |
| review | TEXT    | User review                    |

## 🎨 Screenshots & Demo

### Home Page
- Welcome message and project description
- Top 3 recommended books with star ratings
- Quick action cards for easy navigation

### Add Book Page
- Clean, validated form with real-time feedback
- Character counter for reviews
- Dropdown genre selection

### View All Books Page
- Searchable and filterable table
- Star rating visualization
- Delete confirmation modal

### Recommendations Page
- Highly-rated books section
- Books organized by genre
- Collapsible sections for better organization

## 🚢 Deployment (Optional)

### Deploy to Render

1. Create a `render.yaml` file:
   ```yaml
   services:
     - type: web
       name: book-review-hub
       env: python
       buildCommand: pip install -r requirements.txt
       startCommand: gunicorn app:app
   ```

2. Add `gunicorn` to `requirements.txt`:
   ```
   gunicorn==21.2.0
   ```

3. Push to GitHub and connect to Render

### Deploy to Heroku

1. Create a `Procfile`:
   ```
   web: gunicorn app:app
   ```

2. Add `gunicorn` to `requirements.txt`

3. Deploy using Heroku CLI:
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

## 🔧 Development

### Running in Debug Mode
The application runs in debug mode by default for development:
```python
app.run(debug=True, host='127.0.0.1', port=5000)
```

### Making Changes
1. Edit the files in your preferred code editor
2. Save changes
3. Flask will automatically reload (in debug mode)
4. Refresh your browser to see changes

## 📝 Git Usage

### Initialize Git Repository
```bash
git init
git add .
git commit -m "Initial commit: Book Review & Recommendation Hub"
```

### Push to GitHub
```bash
git remote add origin https://github.com/yourusername/book-review-hub.git
git branch -M main
git push -u origin main
```

### Commit Best Practices
- Make frequent commits with meaningful messages
- Example commit messages:
  - `feat: Add book deletion functionality`
  - `fix: Resolve search filter bug`
  - `style: Update card hover effects`
  - `docs: Update README with deployment instructions`

## 🤝 Contributing

This is a learning project, but contributions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available for educational purposes.

## 👨‍💻 Author

Created as a full-stack web development learning project.

## 🙏 Acknowledgments

- **Flask** - Lightweight and powerful Python web framework
- **Bootstrap** - Beautiful, responsive UI components
- **jQuery** - Simplified JavaScript library
- **Bootstrap Icons** - Comprehensive icon library

## 📞 Support

If you encounter any issues or have questions:
1. Check the setup instructions carefully
2. Ensure all dependencies are installed
3. Verify Python version (3.7+)
4. Check that port 5000 is not in use

## 🎓 Learning Outcomes

By building this project, you will learn:
- ✅ Flask web framework fundamentals
- ✅ SQLite database operations
- ✅ RESTful API design
- ✅ Jinja2 templating
- ✅ Bootstrap 5 components
- ✅ JavaScript/jQuery DOM manipulation
- ✅ Form validation (client and server-side)
- ✅ Git version control
- ✅ Project structure and organization
- ✅ Responsive web design

## 🚀 Future Enhancements (Optional)

- [ ] User authentication and login system
- [ ] Book cover image uploads
- [ ] Export books to CSV/PDF
- [ ] Social sharing features
- [ ] Advanced search with multiple filters
- [ ] Book statistics and analytics
- [ ] Dark mode toggle
- [ ] API endpoints for mobile apps

---

**Happy Reading! 📚**
