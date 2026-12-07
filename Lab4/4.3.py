'''
Knuth-Moris Pratt pattern matching algorithm
'''

def kmpPatternMatching(text, pattern):
    n = len(text)
    m = len(pattern)

    # Build LPS array
    lps = [0] * m
    length = 0
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    # KMP Search
    positions = []
    comparisons = 0

    i = 0  # text index
    j = 0  # pattern index

    while i < n:
        comparisons += 1

        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == m:
                positions.append(i - j)
                j = lps[j - 1]
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    totalMatches = len(positions)

    if totalMatches == 0:
        positions = None

    return lps, positions, totalMatches, comparisons