import os
import json
import re
import mimetypes
from datetime import datetime
from flask import Flask, render_template, request, jsonify, send_file

app = Flask(__name__)

# --- CONFIGURATION ---
# The directory to scan for files. 
# Change this to the specific folder you want to process.
TARGET_ROOT = r"C:\Users\charl\AI\EstateLawyer\SJR\MISSING-DOCS-STAGING"
QUEUE_FILE = "file_queue.json"
IGNORE_FILE = "_ignore_files.txt"

# Regex to identify files that are ALREADY correctly named.
# Matches: YYYY-MM-DD.Description.ext
VALID_PATTERN = re.compile(r'^\d{4}-\d{2}-\d{2}\..+\..+$')

def load_queue():
    if os.path.exists(QUEUE_FILE):
        with open(QUEUE_FILE, 'r') as f:
            return json.load(f)
    return []

def save_queue(queue):
    with open(QUEUE_FILE, 'w') as f:
        json.dump(queue, f, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/scan', methods=['POST'])
def scan_files():
    """Scans TARGET_ROOT for files not matching the naming convention."""
    queue = []
    print(f"Scanning {TARGET_ROOT}...")
    
    ignored_files = set()
    ignore_path = os.path.join(TARGET_ROOT, IGNORE_FILE)
    if os.path.exists(ignore_path):
        with open(ignore_path, 'r') as f:
            for line in f:
                if line.strip():
                    # Store normalized absolute path for comparison
                    ignored_files.add(os.path.normcase(os.path.abspath(line.strip())))

    for root, dirs, files in os.walk(TARGET_ROOT):
        for file in files:
            # Skip system files or the queue file itself
            if file.startswith('.') or file == QUEUE_FILE or file == IGNORE_FILE or file == 'Thumbs.db':
                continue
            
            full_path = os.path.abspath(os.path.join(root, file))
            
            # Check against ignored files using normalized path
            if os.path.normcase(full_path) in ignored_files:
                continue

            if not VALID_PATTERN.match(file):
                queue.append(full_path)
    
    save_queue(queue)
    return jsonify({"count": len(queue), "message": f"Found {len(queue)} files to process."})

@app.route('/api/next', methods=['GET'])
def get_next_file():
    """Returns the next file in the queue."""
    queue = load_queue()
    
    # Load ignored files to ensure we don't serve them
    ignored_files = set()
    ignore_path = os.path.join(TARGET_ROOT, IGNORE_FILE)
    if os.path.exists(ignore_path):
        with open(ignore_path, 'r') as f:
            for line in f:
                if line.strip():
                    ignored_files.add(os.path.normcase(os.path.abspath(line.strip())))

    # Filter out files that might have been moved/deleted externally OR are ignored
    valid_queue = []
    dirty = False
    for f in queue:
        if not os.path.exists(f):
            dirty = True
            continue
        if os.path.normcase(os.path.abspath(f)) in ignored_files:
            dirty = True
            continue
        valid_queue.append(f)
    
    if dirty:
        save_queue(valid_queue)
        queue = valid_queue

    if not queue:
        return jsonify({"file": None})

    current_file = queue[0]
    filename = os.path.basename(current_file)
    
    # Try to guess a date from the filename if possible, to pre-fill the form
    guessed_date = ""
    date_match = re.search(r'(\d{4})[-\.](\d{2})[-\.](\d{2})', filename)
    if date_match:
        guessed_date = f"{date_match.group(1)}-{date_match.group(2)}-{date_match.group(3)}"
    
    return jsonify({
        "file": {
            "path": current_file,
            "name": filename,
            "dir": os.path.dirname(current_file),
            "guessed_date": guessed_date
        },
        "remaining": len(queue)
    })

@app.route('/api/view')
def view_file():
    """Serves the file content for the viewer."""
    file_path = request.args.get('path')
    if not file_path or not os.path.exists(file_path):
        return "File not found", 404
    return send_file(file_path)

@app.route('/api/process', methods=['POST'])
def process_file():
    """Renames or deletes the file."""
    data = request.json
    action = data.get('action')
    original_path = data.get('path')
    
    if not original_path or not os.path.exists(original_path):
        # Remove from queue if it doesn't exist
        queue = load_queue()
        if original_path in queue:
            queue.remove(original_path)
            save_queue(queue)
        return jsonify({"status": "error", "message": "File not found on disk"}), 404

    queue = load_queue()

    if action == 'delete':
        try:
            os.remove(original_path)
            if original_path in queue:
                queue.remove(original_path)
                save_queue(queue)
            return jsonify({"status": "success", "message": "File deleted"})
        except Exception as e:
            return jsonify({"status": "error", "message": str(e)}), 500

    elif action == 'ignore':
        try:
            ignore_path = os.path.join(TARGET_ROOT, IGNORE_FILE)
            abs_path = os.path.abspath(original_path)
            with open(ignore_path, 'a') as f:
                f.write(abs_path + '\n')
            
            # Robust removal from queue using normalized paths
            target_norm = os.path.normcase(abs_path)
            new_queue = [f for f in queue if os.path.normcase(os.path.abspath(f)) != target_norm]
            
            if len(new_queue) != len(queue):
                save_queue(new_queue)
                
            return jsonify({"status": "success", "message": "File ignored"})
        except Exception as e:
            return jsonify({"status": "error", "message": str(e)}), 500

    elif action == 'rename':
        new_date = data.get('date') # YYYY-MM-DD
        description = data.get('description')
        
        if not new_date or not description:
            return jsonify({"status": "error", "message": "Date and description required"}), 400

        # Sanitize description
        safe_desc = "".join([c for c in description if c.isalpha() or c.isdigit() or c in (' ', '-', '_')]).strip()
        
        directory = os.path.dirname(original_path)
        extension = os.path.splitext(original_path)[1]
        
        new_filename = f"{new_date}.{safe_desc}{extension}"
        new_path = os.path.join(directory, new_filename)
        
        try:
            os.rename(original_path, new_path)
            if original_path in queue:
                queue.remove(original_path)
                save_queue(queue)
            return jsonify({"status": "success", "message": f"Renamed to {new_filename}"})
        except Exception as e:
            return jsonify({"status": "error", "message": str(e)}), 500

    return jsonify({"status": "error", "message": "Invalid action"}), 400

if __name__ == '__main__':
    print(f"Starting server. Root directory: {TARGET_ROOT}")
    app.run(debug=True, port=5000)
