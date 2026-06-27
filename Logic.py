
def fill(A, n):
    #A is the list which has less than n elements
    if n > len(A):
        for i in range(n - len(A)):
            A.insert(0, False)
    return A

def comparison_1bit(a, b):
    c = a and b
    d = (not a) and (not b)
    e = c or d #a == b
    f = a and (not b)# a > b
    g = b and (not a)# b > a
    return [e, f, g]

def comparison_2bit(A, B):
    fill(A, 2)
    fill(B, 2)
    c = comparison_1bit(A[0], B[0])
    if c[0]:#A0 = B0
        d = comparison_1bit(A[1], B[1])
        e = d[0]  # A == B
        f = d[1]  # A > B
        g = d[2]  # B > A
    if c[1]:#A0 > B0
        e = False#A = B
        f = True#A > B
        g = False#B > A
    if c[2]:#A0 < B0
        e = False#A = B
        f = False#A > B
        g = True#B > A

    return [e, f, g]

def comparison_4bit(A, B):
    fill(A, 4)
    fill(B, 4)
    c = comparison_2bit(A[:2], B[:2])
    if c[0]:
        d = comparison_2bit(A[2:4], B[2:4])
        e = d[0]  # A == B
        f = d[1]  # A > B
        g = d[2]  # B > A
    if c[1]:
        e = False#A = B
        f = True#A > B
        g = False#B > A
    if c[2]:
        e = False#A = B
        f = False#A > B
        g = True#B > A

    return [e, f, g]

def comparison_16bit(A, B):
    fill(A, 16)
    fill(B, 16)
    c = comparison_4bit(A[:4], B[:4])
    if c[0]:
        d1 = comparison_4bit(A[4:8], B[4:8])
        e = d1[0]  # A == B
        f = d1[1]  # A > B
        g = d1[2]  # B > A
        if e:
            d2 = comparison_4bit(A[8:12], B[8:12])
            e = d2[0]  # A == B
            f = d2[1]  # A > B
            g = d2[2]  # B > A
            if e:
                d3 = comparison_4bit(A[12:16], B[12:16])
                e = d3[0]  # A == B
                f = d3[1]  # A > B
                g = d3[2]  # B > A
    if c[1]:
        e = False#A = B
        f = True#A > B
        g = False#B > A
    if c[2]:
        e = False#A = B
        f = False#A > B
        g = True#B > A

    return [e, f, g]

def comparison_64bit(A, B):
    fill(A, 64)
    fill(B, 64)
    c = comparison_16bit(A[:16], B[:16])
    if c[0]:
        d1 = comparison_16bit(A[16:32], B[16:32])
        e = d1[0]  # A == B
        f = d1[1]  # A > B
        g = d1[2]  # B > A
        if e:
            d2 = comparison_16bit(A[32:48], B[32:48])
            e = d2[0]  # A == B
            f = d2[1]  # A > B
            g = d2[2]  # B > A
            if e:
                d3 = comparison_16bit(A[48:64], B[48:64])
                e = d3[0]  # A == B
                f = d3[1]  # A > B
                g = d3[2]  # B > A
    if c[1]:
        e = False#A = B
        f = True#A > B
        g = False#B > A
    if c[2]:
        e = False#A = B
        f = False#A > B
        g = True#B > A

    return [e, f, g]

A = [
    True, False, False, True,
]

B = [
    True, False, False, True,
]
print(comparison_64bit(A, B))