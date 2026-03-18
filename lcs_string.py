def lcsString_recursive(x: str, y: str, i, j, n, m):
    if(i==n or j==m):
        return ""
    if(x[i]==y[j]):
        return x[i]+lcsString_recursive(x, y, i+1, j+1, n, m)
    a = lcsString_recursive(x, y, i+1, j, n, m)
    b = lcsString_recursive(x, y, i, j+1, n, m)
    if(len(a)<len(b)):
        return b
    return a

def lcsString(x: str, y: str):
    n = len(x)
    m = len(y)
    return lcsString_recursive(x, y, 0, 0, n, m)

X="ABC"
Y="DEFG"

print(lcsString(X, Y))
