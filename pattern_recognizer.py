import re
import sys
import os

def print_header():
    print("=========================================")
    print("   THEORY OF COMPUTATION PROJECT")
    print("   Pattern Recognition Tool")
    print("=========================================")

def get_file_content():
    """Reads content from a file or user input."""
    while True:
        choice = input("\n[1] Load text from file\n[2] Enter text manually\nSelect input method (1/2): ").strip()
        
        if choice == '1':
            path = input("Enter the file path: ").strip()
            if os.path.exists(path):
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        return f.read()
                except Exception as e:
                    print(f"Error reading file: {e}")
            else:
                print("Error: File not found.")
        
        elif choice == '2':
            print("Enter text below (press Enter then Ctrl+Z (Windows) or Ctrl+D (Linux/Mac) to finish):")
            return sys.stdin.read()
            
        else:
            print("Invalid choice. Please try again.")

def find_patterns(text):
    """Menu to select and find patterns."""
    while True:
        print("\n--- PATTERN MENU ---")
        print("1. Find Emails")
        print("2. Find Phone Numbers (Generic)")
        print("3. Find Dates (dd/mm/yyyy)")
        print("4. Custom Regular Expression")
        print("5. Exit")
        
        choice = input("Enter functionality number: ").strip()
        
        pattern = ""
        pattern_name = ""
        
        if choice == '1':
            # Basic Email Regex
            pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
            pattern_name = "Emails"
        elif choice == '2':
            # Generic Phone Number (Matches various formats like 123-456-7890, (123) 456 7890)
            pattern = r'\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
            pattern_name = "Phone Numbers"
        elif choice == '3':
            # Date format dd/mm/yyyy
            pattern = r'\b(0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/\d{4}\b'
            pattern_name = "Dates"
        elif choice == '4':
            pattern = input("Enter your Custom Regex: ").strip()
            pattern_name = "Custom Regex"
        elif choice == '5':
            return
        else:
            print("Invalid selection.")
            continue
            
        print(f"\nSearching for {pattern_name} using regex: {pattern}")
        
        try:
            matches = re.finditer(pattern, text)
            match_list = [m.group() for m in matches]
            
            count = len(match_list)
            print(f"\nFound {count} matches:")
            print("-" * 30)
            if count > 0:
                for i, match in enumerate(match_list, 1):
                    print(f"{i}. {match}")
            else:
                print("No matches found.")
            print("-" * 30)
            
        except re.error as e:
            print(f"Invalid Regular Expression: {e}")

def main():
    print_header()
    try:
        content = get_file_content()
        if content:
            print("\nText loaded successfully!")
            find_patterns(content)
    except KeyboardInterrupt:
        print("\nExiting...")

if __name__ == "__main__":
    main()
