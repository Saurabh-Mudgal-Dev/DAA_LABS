'''
Observed runtime and theoretical complexity comparison
'''

def complexityComparison(testCases):
    results = []

    for scenario, text, pattern in testCases:
        n = len(text)
        m = len(pattern)

        naiveUnits = 0
        for i in range(n - m + 1):
            for j in range(m):
                naiveUnits += 1
                if text[i + j] != pattern[j]:
                    break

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
                if length:
                    length = lps[length - 1]
                else:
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
                if j:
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

        observedBest = "+".join(best)

        if scenario == "SIMPLE_TEXT":
            theoretical = "Naive"
        elif scenario == "LONG_REPETITIVE":
            theoretical = "KMP"
        else:  # HASH_BASED_SEARCH
            theoretical = "Rabin-Karp"

        suitability = "Suitable" if theoretical in best else "Not Suitable"

        results.append((
            scenario,
            naiveUnits,
            rabinUnits,
            kmpUnits,
            observedBest,
            theoretical,
            suitability
        ))

    return results