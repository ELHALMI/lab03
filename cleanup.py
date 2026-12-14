import os
import glob

def cleanup_dump_files(directory=".", max_files=7):
    """
    Check *.dump files in directory.
    If count >= max_files, delete the oldest ones to keep only (max_files - 1).
    
    Args:
        directory: Path to search for .dump files (default: current directory)
        max_files: Threshold number of files (default: 7)
    """
    # Find all .dump files
    dump_files = glob.glob(os.path.join(directory, "*.dump"))
    
    count = len(dump_files)
    print(f"Found {count} .dump file(s)")
    
    if count >= max_files:
        # Sort by modification time (oldest first)
        dump_files.sort(key=lambda f: os.path.getmtime(f))
        
        # Keep the newest (max_files - 1) files, delete the rest
        files_to_delete = dump_files[:count - (max_files - 1)]
        
        for file_path in files_to_delete:
            try:
                os.remove(file_path)
                print(f"Deleted: {file_path}")
            except OSError as e:
                print(f"Error deleting {file_path}: {e}")
        
        print(f"Kept {max_files - 1} newest file(s)")
    else:
        print(f"No deletion needed (threshold: {max_files})")


if __name__ == "__main__":
    cleanup_dump_files(directory="d:\\backup", max_files=3)
