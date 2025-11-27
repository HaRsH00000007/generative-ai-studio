import json
from pathlib import Path

def migrate_prompt_history():
    """
    Migrate old prompt_history.json format to new format
    """
    history_file = Path("prompt_history.json")
    
    if not history_file.exists():
        print("No history file found. Skipping migration.")
        return
    
    # Load old history
    with open(history_file, 'r') as f:
        history = json.load(f)
    
    # Create backup
    backup_file = Path("prompt_history_backup.json")
    with open(backup_file, 'w') as f:
        json.dump(history, f, indent=2)
    print(f"✅ Backup created: {backup_file}")
    
    # Migrate each entry
    migrated = []
    for entry in history:
        # Add missing fields with defaults
        if 'asset_type' not in entry:
            entry['asset_type'] = 'image'  # Default to image
        
        if 'metadata' not in entry:
            entry['metadata'] = {}
        
        if 'feedback' not in entry:
            entry['feedback'] = []
        
        migrated.append(entry)
    
    # Save migrated history
    with open(history_file, 'w') as f:
        json.dump(migrated, f, indent=2)
    
    print(f"✅ Migrated {len(migrated)} entries successfully!")
    print(f"📁 Original backed up to: {backup_file}")

if __name__ == "__main__":
    migrate_prompt_history()