from functools import reduce

stopwords = set(['the', 'and', 'is', 'in', 'to', 'of', 'a'])

def remove_stopwords(tokens):
    # filter out stopwords
    return list(filter(lambda w: w not in stopwords, tokens))

def filter_long_words(tokens, n):
    # filter words longer than n dynamically
    return list(filter(lambda w: len(w) > n, tokens))

def frequency(tokens):
    # aggregate frequencies using reduce
    def reducer(acc, word):
        acc[word] = acc.get(word, 0) + 1
        return acc
    return reduce(reducer, tokens, {})
