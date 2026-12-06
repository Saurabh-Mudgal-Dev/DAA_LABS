'''
Rabin-Karp string matching algorithm
'''

def rabinKarp(text, pattern):
    d = 256
    q = 101

    n = len(text)
    m = len(pattern)

    h = 1
    for _ in range(m - 1):
        h = (h * d) % q

    pHash = 0
    tHash = 0

    # Initial hash values
    for i in range(m):
        pHash = (d * pHash + ord(pattern[i])) % q
        tHash = (d * tHash + ord(text[i])) % q

    positions = []
    hashComparisons = 0
    charComparisons = 0

    for i in range(n - m + 1):
        hashComparisons += 1

        if pHash == tHash:
            match = True
            for j in range(m):
                charComparisons += 1
                if text[i + j] != pattern[j]:
                    match = False
                    break
            if match:
                positions.append(i)

        # Rolling hash
        if i < n - m:
            tHash = (d * (tHash - ord(text[i]) * h) + ord(text[i + m])) % q
            if tHash < 0:
                tHash += q

    if not positions:
        positions = None

    return positions, hashComparisons, charComparisons