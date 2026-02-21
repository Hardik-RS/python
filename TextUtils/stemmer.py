# For demo, a dummy stemmer removing common suffixes
def stem(word):
    suffixes = ('ing', 'ly', 'ed', 's')
    for suffix in suffixes:
        if word.endswith(suffix):
            return word[:-len(suffix)]
    return word

def stem_tokens(tokens):
    return list(map(stem, tokens))
