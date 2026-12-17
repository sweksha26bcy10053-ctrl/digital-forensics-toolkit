from pathlib import Path
from datetime import datetime

def collect_metadata(file_path):
    file = Path(file_path)
    if not file.exists() or not file.is_file():
        print("Invalid file path.")
        return None
    info = file.stat()
    metadata = {
        "file_name": file.name,
        "file_extension": file.suffix,
        "file_size": info.st_size,
        "created_time": datetime.fromtimestamp(info.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
        "modified_time": datetime.fromtimestamp(info.st_mtime).strftime("%Y-%m-%d %H:%M:%S")
    }
    return metadata

def display_metadata(metadata):
    if not metadata:
        print("No metadata available.")
        return
    print("\n--- FILE METADATA ---")
    for key, value in metadata.items():
        print(key.replace("_", " ").title() + ":", value)
