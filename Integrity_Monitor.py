
import hashlib
import json
import os

BASELINE_FILE = "baseline.json"

MONITORED_FOLDER = "monitored_files"


def calculate_hash(file_path):

    sha256 = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:

            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        return sha256.hexdigest()

    except OSError as error:
        print(f"Could not read {file_path}: {error}")
        return None



def scan_files():

    file_hashes = {}

    for root, directories, files in os.walk(MONITORED_FOLDER):

        for filename in files:

            full_path = os.path.join(root, filename)

            relative_path = os.path.relpath(
                full_path, MONITORED_FOLDER
            )

            file_hash = calculate_hash(full_path)

            if file_hash is not None:
                file_hashes[relative_path] = file_hash

    return file_hashes


def create_baseline():

    print("\nCreating file integrity baseline...")

    baseline = scan_files()

    with open(BASELINE_FILE, "w") as file:
        json.dump(baseline, file, indent=4)

    print("Baseline created successfully!")
    print(f"Files recorded: {len(baseline)}")

def load_baseline():

    try:
        with open(BASELINE_FILE, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print("Baseline does not exist. Create one first.")
        return None

    except (json.JSONDecodeError, OSError) as error:
        print(f"Could not load baseline: {error}")
        return None

def check_integrity():

    print("\nChecking file integrity...")

    old_hashes = load_baseline()

    if old_hashes is None:
        return

    current_hashes = scan_files()

    modified = []
    deleted = []
    new_files = []

    # Identify modified and deleted files
    for filename, old_hash in old_hashes.items():

        if filename not in current_hashes:
            deleted.append(filename)

        elif current_hashes[filename] != old_hash:
            modified.append(filename)

    # Identify newly created files
    for filename in current_hashes:

        if filename not in old_hashes:
            new_files.append(filename)

    # Display results
    print("\n========== SECURITY REPORT ==========")

    print("\nMODIFIED FILES:")

    if modified:
        for filename in modified:
            print(f"[WARNING] {filename}")
    else:
        print("No modified files detected.")

    print("\nDELETED FILES:")

    if deleted:
        for filename in deleted:
            print(f"[ALERT] {filename}")
    else:
        print("No deleted files detected.")

    print("\nNEW FILES:")

    if new_files:
        for filename in new_files:
            print(f"[NEW] {filename}")
    else:
        print("No new files detected.")

    print("\n========== SCAN COMPLETE ==========")


# Main menu
def main():

    while True:

        print("\n===== FILE INTEGRITY MONITOR =====")
        print("1. Create baseline")
        print("2. Check file integrity")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            create_baseline()

        elif choice == "2":
            check_integrity()

        elif choice == "3":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
