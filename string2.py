a = "Hello, world"
n = len(a)
at = a[:int((n-1)/2):] + " Hi" + a[int((n-1)/2)+1 ::]
print(at)