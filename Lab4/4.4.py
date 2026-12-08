'''
Runtime comparison of naive, rabin-karp and KMP algos
'''

def runtimeComparison(testCases):
    results = []

    for text, pattern in testCases:
        n = len(text)
        m = len(pattern)

        naiveUnits = 0
        matches = 0

        for i in range(n - m + 1):
            match = True
            for j in range(m):
                naiveUnits += 1
                if text[i + j] != pattern[j]:
                    match = False
                    break
            if match:
                matches += 1

        d = 256
        q = 101

        h = 1
        for _ in range(m - 1):
            h = (h * d) % q

        pHash = 0
        tHash = 0

        for i in range(m):
            pHash = (d * pHash + ord(pattern[i])) % q
            tHash = (d * tHash + ord(text[i])) % q

        hashComp = 0
        charComp = 0

        for i in range(n - m + 1):
            hashComp += 1

            if pHash == tHash:
                for j in range(m):
                    charComp += 1
                    if text[i + j] != pattern[j]:
                        break

            if i < n - m:
                tHash = (d * (tHash - ord(text[i]) * h) + ord(text[i + m])) % q
                if tHash < 0:
                    tHash += q

        rabinUnits = hashComp + charComp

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

        kmpUnits = 0
        i = j = 0

        while i < n:
            kmpUnits += 1

            if text[i] == pattern[j]:
                i += 1
                j += 1

                if j == m:
                    j = lps[j - 1]
            else:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1

        minimum = min(naiveUnits, rabinUnits, kmpUnits)
        best = []

        if naiveUnits == minimum:
            best.append("Naive")
        if rabinUnits == minimum:
            best.append("Rabin-Karp")
        if kmpUnits == minimum:
            best.append("KMP")

        bestAlgorithm = "+".join(best)

        results.append((
            n,
            m,
            matches,
            naiveUnits,
            rabinUnits,
            kmpUnits,
            bestAlgorithm
        ))

    return results