import TextUtils as t
text = "The quicker brown foxes were jumping quickly over the lazy dogs and sleeping in the sunshine."

# Tokenize
tokens =t.tokenize(text)

# Remove stopwords
tokens_no_stop =t.remove_stopwords(tokens)

# Filter words longer than 4
long_words =t.filter_long_words(tokens_no_stop, 4)

# Stem tokens
stemmed =t.stem_tokens(long_words)

# Frequency analysis
freq =t.frequency(stemmed)
print(text)
print()
print(freq)
