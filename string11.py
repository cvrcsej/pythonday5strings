str = "wdadawd-wdawhwdgagdva-wdadjhad- - AWdad"
str1 =str.split("-")
print(str1)

for i in str1:
    if i.isspace():
        str1.remove(i)
print(str1)