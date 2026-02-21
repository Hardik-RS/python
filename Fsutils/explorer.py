import os

def recursive_list(path):
    """
    Recursively list all files and folders in a given directory.
    Returns a list of paths.
    """
    items = []
    try:
        for entry in os.scandir(path):
            full_path = entry.path
            items.append(full_path)
            if entry.is_dir(follow_symlinks=False):
                items.extend(recursive_list(full_path)) 
    except PermissionError:
        pass
    return items
