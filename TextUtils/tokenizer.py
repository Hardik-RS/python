import re

def tokenize(text):
    # Lowercase and split by non-word characters
    tokens = re.findall(r'\b\w+\b', text.lower())
    return tokens
