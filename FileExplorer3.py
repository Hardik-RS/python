import Fsutils as f
from datetime import datetime, timedelta

# Directory to explore
path = r"C:\code\python"  

# Recursively list all files and folders
all_items = f.recursive_list(path)

# Define filters
filters = [
    f.size_filter(min_size=0),  
    f.extension_filter('.py'),    
    f.modified_after(datetime.now() - timedelta(days=65)) 
]

# Apply filters
filtered_items = f.apply_filters(all_items, filters)

# Print results
for file_path in filtered_items:
    print(file_path)
