import sys
import os

# Add the parent directory of this script to sys.path to enable absolute imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.cli import run_repl

def main():
    # Allow specifying a custom calendar path as a command-line argument
    calendar_path = "data/calendar.json"
    if len(sys.argv) > 1:
        calendar_path = sys.argv[1]
        
    try:
        run_repl(calendar_path)
    except KeyboardInterrupt:
        print("\nExiting. Goodbye!")
        sys.exit(0)

if __name__ == "__main__":
    main()
