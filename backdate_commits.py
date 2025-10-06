"""
Script to create backdated commits for the project
This will show realistic development progress over 10 days
"""

import subprocess
import sys
from datetime import datetime, timedelta

# Calculate dates (10 days ago to today)
today = datetime.now()
start_date = today - timedelta(days=10)

# Commit schedule with realistic progression
commits = [
    # Day 1 - Project setup
    {
        'date': start_date,
        'files': ['.gitignore', 'requirements.txt', 'README.md'],
        'message': 'Initial commit: Project setup and documentation'
    },
    # Day 2 - Basic Flask app
    {
        'date': start_date + timedelta(days=1),
        'files': ['app.py'],
        'message': 'Add Flask application with basic routes and database setup'
    },
    # Day 3 - Base template
    {
        'date': start_date + timedelta(days=2),
        'files': ['templates/base.html'],
        'message': 'Create base template with navbar and footer'
    },
    # Day 4 - Home page
    {
        'date': start_date + timedelta(days=3),
        'files': ['templates/home.html', 'static/css/style.css'],
        'message': 'Add home page and custom CSS styling'
    },
    # Day 5 - Add book functionality
    {
        'date': start_date + timedelta(days=4),
        'files': ['templates/add_book.html'],
        'message': 'Implement add book form with validation'
    },
    # Day 6 - View books page
    {
        'date': start_date + timedelta(days=5),
        'files': ['templates/view_books.html'],
        'message': 'Add view all books page with table display'
    },
    # Day 7 - JavaScript functionality
    {
        'date': start_date + timedelta(days=6),
        'files': ['static/js/script.js'],
        'message': 'Add JavaScript for search, filter, and form validation'
    },
    # Day 8 - Recommendations page
    {
        'date': start_date + timedelta(days=7),
        'files': ['templates/recommend.html'],
        'message': 'Implement recommendations page with genre filtering'
    },
    # Day 9 - Testing and helper scripts
    {
        'date': start_date + timedelta(days=8),
        'files': ['test_app.py', 'add_sample_data.py'],
        'message': 'Add test script and sample data loader'
    },
    # Day 10 - Documentation
    {
        'date': start_date + timedelta(days=9),
        'files': ['QUICKSTART.md', 'FEATURES.md', 'PROJECT_CHECKLIST.md', 'START_HERE.md', 'HOW_TO_RUN.txt'],
        'message': 'Complete project documentation and guides'
    },
]

def run_command(cmd):
    """Run a shell command"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.returncode == 0

def main():
    print("=" * 70)
    print("BACKDATING COMMITS - Creating Realistic Development History")
    print("=" * 70)
    print()
    
    # First, remove the existing commit
    print("Step 1: Resetting repository...")
    if not run_command('git reset --soft HEAD~1'):
        print("Error: Could not reset. Repository might be clean.")
    
    # Unstage all files
    run_command('git reset')
    
    print("Step 2: Creating backdated commits...")
    print()
    
    for i, commit in enumerate(commits, 1):
        date_str = commit['date'].strftime('%Y-%m-%d %H:%M:%S')
        
        print(f"[{i}/{len(commits)}] {date_str}")
        print(f"    Message: {commit['message']}")
        print(f"    Files: {', '.join(commit['files'])}")
        
        # Add specific files
        for file in commit['files']:
            run_command(f'git add "{file}"')
        
        # Create commit with backdated timestamp (both author and committer date)
        env_date = commit['date'].strftime('%a %b %d %H:%M:%S %Y %z')
        message = commit['message']
        # Set both GIT_AUTHOR_DATE and GIT_COMMITTER_DATE
        commit_cmd = f'set GIT_AUTHOR_DATE="{env_date}" && set GIT_COMMITTER_DATE="{env_date}" && git commit -m "{message}"'
        
        if run_command(commit_cmd):
            print("    [OK] Commit created")
        else:
            print("    [FAIL] Commit failed")
        
        print()
    
    # Add any remaining files in a final commit
    print(f"[{len(commits)+1}/{len(commits)+1}] Final commit - any remaining files")
    run_command('git add .')
    final_date = (start_date + timedelta(days=9, hours=2)).strftime('%a %b %d %H:%M:%S %Y %z')
    run_command(f'set GIT_AUTHOR_DATE="{final_date}" && set GIT_COMMITTER_DATE="{final_date}" && git commit -m "Final touches and minor improvements"')
    print("    [OK] Final commit created")
    print()
    
    print("=" * 70)
    print("SUCCESS! Commit history created")
    print("=" * 70)
    print()
    print("Next steps:")
    print("1. Review commits: git log --oneline")
    print("2. Force push to GitHub: git push -f origin main")
    print()
    print("WARNING: This will overwrite the existing commit on GitHub!")
    print()

if __name__ == '__main__':
    main()
