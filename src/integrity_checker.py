from hash_calculator import calculate_hash
def check_integrity(file_path, original_hash):
    current_hash = calculate_hash(file_path)
    if current_hash is None:
        return False
    if current_hash == original_hash:
        print("File integrity verified. No changes detected.")
        return True
    else:
        print("WARNING: File has been modified!")
        return False
