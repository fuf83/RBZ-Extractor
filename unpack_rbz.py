import os
import sys
import zipfile
import json
from tkinter import filedialog, messagebox, Tk
from pathlib import Path

# Configuration file to store the extraction path
CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")

def load_config():
    """Load the saved extraction path from config file."""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            config = json.load(f)
            return config.get('extraction_path', '')
    return ''

def save_config(extraction_path):
    """Save the extraction path to config file."""
    config = {'extraction_path': extraction_path}
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f)

def select_extraction_folder():
    """Open folder selection dialog and return the selected path."""
    root = Tk()
    root.withdraw()  # Hide the main window
    folder_path = filedialog.askdirectory(title="Select Extraction Folder")
    root.destroy()
    return folder_path

def extract_rbz(file_path, extraction_path):
    """Extract RBZ file to the specified folder."""
    try:
        # Extract the RBZ file (which is essentially a ZIP file) directly to the extraction path
        with zipfile.ZipFile(file_path, 'r') as zip_ref:
            zip_ref.extractall(extraction_path)
        
        print(f"Successfully extracted {file_path} to {extraction_path}")
        return True
    except Exception as e:
        print(f"Error extracting {file_path}: {str(e)}")
        return False

def main():
    # Load saved extraction path
    extraction_path = load_config()
    
    # Always show folder selection dialog with the saved path as default
    root = Tk()
    root.withdraw()  # Hide the main window
    folder_path = filedialog.askdirectory(title="Select Extraction Folder", initialdir=extraction_path if extraction_path else "")
    root.destroy()
    
    if not folder_path:
        print("No extraction folder selected. Exiting.")
        return
    
    extraction_path = folder_path
    # Save the selected path for future use
    save_config(extraction_path)
    
    # Process command line arguments (the RBZ files to extract)
    # Clean up arguments from potential quotes
    raw_args = sys.argv[1:] if len(sys.argv) > 1 else []
    rbz_files = [arg.strip('"') for arg in raw_args]
    
    if not rbz_files:
        print("No RBZ files provided.")
        return
    
    # Extract each RBZ file
    for rbz_file in rbz_files:
        if rbz_file.lower().endswith('.rbz'):
            # Remove quotes from the file path if present
            clean_file_path = rbz_file.strip('"')
            if os.path.exists(clean_file_path):
                extract_rbz(clean_file_path, extraction_path)
            else:
                print(f"File does not exist: {clean_file_path}")
        else:
            print(f"File is not an RBZ file: {rbz_file}")
    

if __name__ == "__main__":
    main()
