from inventory import get_file_inventory, display_inventory
from hash_calculator import calculate_hash
from metadata_collector import collect_metadata, display_metadata
from integrity_checker import check_integrity
def main():
    print("\n=== DIGITAL FORENSICS TOOLKIT ===")
    print("1. File Inventory")
    print("2. Calculate SHA-256 Hash")
    print("3. Collect File Metadata")
    print("4. Check File Integrity")
    choice = input("\nEnter your choice: ")
    if choice == "1":
        path = input("Enter folder path: ")
        inventory = get_file_inventory(path)
        display_inventory(inventory)
    elif choice == "2":
        path = input("Enter file path: ")
        print("SHA-256:", calculate_hash(path))
    elif choice == "3":
        path = input("Enter file path: ")
        metadata = collect_metadata(path)
        display_metadata(metadata)
    elif choice == "4":
        path = input("Enter file path: ")
        original_hash = input("Enter original SHA-256 hash: ")
        check_integrity(path, original_hash)
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
