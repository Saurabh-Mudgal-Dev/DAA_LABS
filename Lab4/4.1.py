'''
Naive pattern matching algorithm
'''

def naivePatternMatching(text, pattern):
    n = len(text)
    m = len(pattern)

    positions = []
    comparisons = 0

    for i in range(n - m + 1):
        match = True

        for j in range(m):
            comparisons += 1
            if text[i + j] != pattern[j]:
                match = False
                break

        if match:
            positions.append(i)

    totalMatches = len(positions)

    if totalMatches == 0:
        positions = None

    return positions, totalMatches, comparisons