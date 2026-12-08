"""Vérifie l'équilibre des parenthèses, crochets et accolades d'une formule Power Fx (hors chaînes et identifiants entre apostrophes)."""
def check(src):
    st = []; i = 0; n = len(src); pairs = {')': '(', ']': '[', '}': '{'}
    while i < n:
        c = src[i]
        if c == '"':
            j = i + 1
            while j < n:
                if src[j] == '"':
                    if j + 1 < n and src[j + 1] == '"': j += 2; continue
                    break
                j += 1
            i = j + 1; continue
        if c == "'":
            j = src.find("'", i + 1)
            while j != -1 and j + 1 < n and src[j + 1] == "'":
                j = src.find("'", j + 2)
            i = (j if j != -1 else n) + 1; continue
        if src.startswith('//', i):
            j = src.find('\n', i); i = n if j == -1 else j; continue
        if c in '([{': st.append((c, i))
        elif c in ')]}':
            if not st or st[-1][0] != pairs[c]: return f'déséquilibre à {i}: {src[max(0,i-60):i+20]!r}'
            st.pop()
        i += 1
    return 'ok' if not st else f'non fermé à {st[-1][1]}: {src[st[-1][1]:st[-1][1]+60]!r}'
