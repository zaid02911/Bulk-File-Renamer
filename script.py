import os
from pathlib import Path


def main():
    """Main function that orchestrates the bulk file renaming process."""
    print("=" * 50)
    print("🔄 BULK FILE RENAMER TOOL")
    print("=" * 50)

    # Display main menu and handle user choice
    while True:
        user_choice = display_main_menu()

        if user_choice == "1":
            # Rename files option
            start_renaming_process()
        elif user_choice == "2":
            # Undo renaming option
            execute_undo_operation()
        elif user_choice == "3":
            # Exit program
            print("👋 Thank you for using Bulk File Renamer!")
            break
        else:
            print("❌ Invalid choice! Please try again.")


def display_main_menu():
    """Display the main menu and return user selection."""
    print("\n🏠 MAIN MENU")
    print("1. Rename files in directory")
    print("2. Undo last renaming operation")
    print("3. Exit program")
    return input("Please choose an option (1/2/3): ").strip()


def start_renaming_process():
    """Main workflow for file renaming process."""
    # Get directory path from user
    directory_path = input("\n📁 Enter your directory path: ").strip()

    # Validate if path exists
    if not os.path.exists(directory_path):
        print("❌ Error: The directory path does not exist!")
        return

    # Execute the complete renaming workflow
    execute_renaming_workflow(directory_path)


def execute_renaming_workflow(directory_path):
    """Execute the complete file renaming workflow."""
    # Step 1: Get list of files from directory
    original_files = get_directory_files(directory_path)
    if not original_files:
        print("📁 No files found in the directory!")
        return

    # Step 2: Allow user to sort files
    sorted_files = sort_file_list(original_files, directory_path)

    # Step 3: Get naming pattern from user
    naming_pattern = get_naming_components()

    # Step 4: Generate new filenames
    new_filenames = create_new_filenames(sorted_files, naming_pattern)

    # Step 5: Show preview of changes
    changes_list = display_changes_preview(sorted_files, new_filenames)

    # Step 6: Apply changes if user confirms
    if confirm_renaming_operation():
        perform_file_renaming(changes_list, directory_path)
    else:
        print("❌ Renaming operation cancelled.")


def sort_file_list(file_list, directory_path):
    """Allow user to sort files by different criteria (does not filter files)."""
    print("\n📊 SORTING OPTIONS:")
    print("   Do you want to sort the files?")
    wants_sort = input("   Enter 1 for Yes, 0 for No: ").strip()

    if wants_sort == "1":
        print("\n🎯 SORT BY CRITERIA:")
        print("   a - File type (extension)")
        print("   b - Date modified")
        print("   c - File size")
        print("   d - File name (alphabetical)")

        sort_criteria = input("   Choose sorting method (a/b/c/d): ").strip().lower()

        if sort_criteria == "a":
            # Sort by file extension
            file_list.sort(key=lambda filename: filename.split(".")[-1].lower())
            print("✅ Files sorted by file type")
        elif sort_criteria == "b":
            # Sort by modification time (oldest first)
            file_list.sort(
                key=lambda f: os.path.getmtime(os.path.join(directory_path, f))
            )
            print("✅ Files sorted by modification date")
        elif sort_criteria == "c":
            # Sort by file size (smallest first)
            file_list.sort(
                key=lambda f: os.path.getsize(os.path.join(directory_path, f))
            )
            print("✅ Files sorted by file size")
        elif sort_criteria == "d":
            # Sort alphabetically by filename
            file_list.sort()
            print("✅ Files sorted by name")
        else:
            print("❌ Invalid choice! Keeping original order.")

    return file_list


def get_directory_files(directory_path):
    """Get all files from the specified directory."""
    try:
        all_items = os.listdir(directory_path)
        # Filter out directories, keep only files
        files_only = [
            item
            for item in all_items
            if os.path.isfile(os.path.join(directory_path, item))
        ]
        return files_only
    except Exception as error:
        print(f"❌ Error reading directory: {error}")
        return []


def get_naming_components():
    """Get prefix, main name, and suffix from user for naming pattern."""
    print("\n🎨 FILE NAMING CONFIGURATION")
    print("   Enter components for new filenames (press Enter to skip any):")

    user_prefix = input("   Prefix (added at beginning): ").strip()
    user_main_name = input("   Main name: ").strip()
    user_suffix = input("   Suffix (added at end): ").strip()

    # Combine all components into final naming pattern
    final_pattern = user_prefix + user_main_name + user_suffix

    if final_pattern:
        print(f"✅ Your naming pattern: {final_pattern}")
    else:
        print("⚠️  Using default numbering pattern")
        final_pattern = "file"

    return final_pattern


def create_new_filenames(original_files, naming_pattern):
    """Generate new filenames while preserving original file extensions."""
    new_names_list = []

    for index, original_file in enumerate(original_files):
        # Extract file extension from original filename
        file_extension = (
            "." + original_file.split(".")[-1] if "." in original_file else ""
        )

        # Create new filename with sequential numbering
        new_filename = f"{naming_pattern}_{index}{file_extension}"
        new_names_list.append(new_filename)

    return new_names_list


def display_changes_preview(original_files, new_filenames):
    """Display preview of all changes before applying them."""
    print("\n" + "=" * 60)
    print("👀 PREVIEW - Changes that will be applied:")
    print("=" * 60)

    changes_list = []

    for i, (old_name, new_name) in enumerate(zip(original_files, new_filenames), 1):
        change_entry = f"{old_name}-->{new_name}"
        changes_list.append(change_entry)
        print(f"  {i:2d}. {old_name}")
        print(f"      → {new_name}")

    print(f"\n📊 Total files that will be renamed: {len(changes_list)}")
    print("=" * 60)

    return changes_list


def confirm_renaming_operation():
    """Ask user for confirmation before renaming files."""
    print("\n⚠️  CONFIRMATION REQUIRED")
    user_response = input("Proceed with renaming? (yes/no): ").strip().lower()
    return user_response in ["yes", "y", "1"]


def save_undo_information(change_list):
    """Save original filenames to allow undo operation later."""
    # TODO: Implement undo file saving logic
    with open("changes_names.txt", "w") as file:
        st = ""
        for item in change_list:
            st += item + "\n"
        file.write(st)


def execute_undo_operation():
    """Restore files to their original names using undo information."""
    # TODO: Implement undo functionality
    directory_path = input("\n📁 Enter your directory path: ").strip()
    print("\n🔄 UNDO FEATURE")
    flag = confirm_renaming_operation()
    if flag:
        st = ""
        with open("changes_names.txt", "r") as file:
            st = file.read()
        lines = st.split("\n")
        old_names = []
        new_names = []
        for i in range(len(lines)):
            change = lines[i].split("-->")
            new_names.append(change[0])
            old_names.append(change[-1])
        changes_list = display_changes_preview(old_names, new_names)
        perform_file_renaming(changes_list, directory_path)


def perform_file_renaming(change_list, directory_path):
    """Execute the actual file renaming operations."""
    print("\n🔄 APPLYING CHANGES...")

    # Save information for potential undo operation

    success_count = 0

    for change_entry in change_list:
        try:
            # Parse the change entry format: "old_name-->new_name"
            old_name, new_name = change_entry.split("-->")

            # Create full file paths
            old_file_path = os.path.join(directory_path, old_name)
            new_file_path = os.path.join(directory_path, new_name)

            # Perform the actual file rename operation
            os.rename(old_file_path, new_file_path)
            print(f"✅ Renamed: {old_name} → {new_name}")
            success_count += 1

        except FileNotFoundError:
            print(f"❌ File not found: {old_name}")
        except PermissionError:
            print(f"❌ Permission denied: {old_name}")
        except Exception as error:
            print(f"❌ Error renaming {old_name}: {error}")

    # Display final results summary
    print(f"\n📊 OPERATION COMPLETE:")
    print(f"   ✅ Successfully renamed: {success_count} files")
    print(f"   📁 Total processed: {len(change_list)} files")
    print("   ✅ Changes has been saved Successfully")
    save_undo_information(change_list)


if __name__ == "__main__":
    main()
