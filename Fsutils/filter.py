import os
from datetime import datetime

# Filter by size in bytes
size_filter = lambda min_size=0, max_size=float('inf'): lambda f: os.path.isfile(f) and min_size <= os.path.getsize(f) <= max_size

# Filter by file extension
extension_filter = lambda *exts: lambda f: os.path.isfile(f) and f.lower().endswith(tuple(exts))

# Filter by modified date
modified_after = lambda date: lambda f: os.path.isfile(f) and datetime.fromtimestamp(os.path.getmtime(f)) > date

# Apply multiple filters
def apply_filters(items, filters):
    for f in filters:
        items = list(filter(f, items))
    return items
