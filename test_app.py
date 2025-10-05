"""
Quick test script to verify the Flask app works
"""
import sys
print("Python version:", sys.version)

try:
    import flask
    print("Flask version:", flask.__version__)
    print("Flask imported successfully!")
except ImportError as e:
    print("Error importing Flask:", e)
    sys.exit(1)

try:
    from app import app, init_db
    print("App imported successfully!")
    
    # Test database initialization
    init_db()
    print("Database initialized successfully!")
    
    # Test that routes are registered
    print("\nRegistered routes:")
    for rule in app.url_map.iter_rules():
        print(f"  {rule.endpoint}: {rule.rule}")
    
    print("\n[SUCCESS] All checks passed! The application is ready to run.")
    print("\nTo start the server, run:")
    print("  python app.py")
    print("\nThen visit: http://127.0.0.1:5000/")
    
except Exception as e:
    print("Error:", e)
    import traceback
    traceback.print_exc()
    sys.exit(1)
