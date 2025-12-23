a = "dwaiuh18763wajda93q432h"
b=0
c=0
for i in a:
    if i.isnumeric():
        b += int(i)
        c += 1
print(b, (b/c))