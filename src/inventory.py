
from pathlib import Path
def get_file_inventory(folder_path):
    folder = Path(folder_path)
    inventory = []
    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path.")
        return inventory
    for file in folder.rglob("*"):
        if file.is_file():
            details = {"file_name": file.name, "file_path": str(file), "file_size": file.stat().st_size}
            inventory.append(details)
    return inventory

def display_inventory(inventory):
    if not inventory:
        print("No files found.")
        return
    print("\n--- FILE INVENTORY ---")
    for item in inventory:
        print("File Name:", item["file_name"])
        print("File Path:", item["file_path"])
        print("File Size:", item["file_size"], "bytes")
        print("-" * 35)
