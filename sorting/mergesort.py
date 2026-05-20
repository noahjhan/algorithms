def merge(lhs, rhs):
    merged = []
    i = 0
    j = 0

    while i < len(lhs) and j < len(rhs):
        if lhs[i] <= rhs[j]:
            merged.append(lhs[i])
            i += 1
        else:
            merged.append(rhs[j])
            j += 1

    merged.extend(lhs[i:])
    merged.extend(rhs[j:])

    return merged

def mergesort(elems):
    if len(elems) <= 1:
        return elems

    mid = len(elems) // 2
    lhs = elems[:mid]
    rhs = elems[mid:]

    return merge(mergesort(lhs), mergesort(rhs))
