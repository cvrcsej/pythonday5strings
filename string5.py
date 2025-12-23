h = "aWda11jhdad$$wahdaiAWDadba"
a,l,u,n,s = 0,0,0,0,0

for i in h:
    if i.isalpha():
        a += 1
        if i.islower():
            l += 1
        else:
            u += 1
    elif i.isnumeric():
        n += 1
    else:
        s += 1
print(a, l, u, n, s)