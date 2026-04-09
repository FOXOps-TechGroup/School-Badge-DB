import os
import json
import shutil
from datetime import datetime

# Configuration
SOURCE_DIR = 'tmp_logos/name'
TARGET_DIR = 'logos'
MANIFEST_FILE = 'manifest.json'
ALIASES_FILE = 'aliases.json' # Pre-defined aliases file

def update_manifest():
    # Ensure target directory exists
    if not os.path.exists(TARGET_DIR):
        os.makedirs(TARGET_DIR)

    # Load existing manifest or create new one
    if os.path.exists(MANIFEST_FILE):
        with open(MANIFEST_FILE, 'r', encoding='utf-8') as f:
            manifest = json.load(f)
    else:
        manifest = {
            "version": "1.0",
            "last_updated": "",
            "schools": {},
            "aliases": {}
        }

    # Load aliases if exists
    if os.path.exists(ALIASES_FILE):
        with open(ALIASES_FILE, 'r', encoding='utf-8') as f:
            manifest['aliases'].update(json.load(f))

    # Process files
    files = [f for f in os.listdir(SOURCE_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.svg'))]
    
    updated_count = 0
    for filename in files:
        school_name = os.path.splitext(filename)[0]
        # Copy file to logos/
        shutil.copy2(os.path.join(SOURCE_DIR, filename), os.path.join(TARGET_DIR, filename))
        
        # Update schools mapping
        manifest['schools'][school_name] = filename
        updated_count += 1

    # Update metadata
    manifest['last_updated'] = datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    
    # Save manifest
    with open(MANIFEST_FILE, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"Successfully processed {updated_count} logos.")
    print(f"Manifest updated: {MANIFEST_FILE}")

if __name__ == "__main__":
    if not os.path.exists(SOURCE_DIR):
        print(f"Source directory {SOURCE_DIR} not found!")
    else:
        update_manifest()
