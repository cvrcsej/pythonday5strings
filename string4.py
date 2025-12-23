a = "wAWDHBJDadwajaaiwdaHHJAAz"
str1, str2 = "", ""
for i in a:
    if i.islower():
        str1 += i
    else:
        str2 += i
print(str1 + str2)