str1 = "dwadiuhhvagds"
str2 = "dwadiuhhvagds"


if (len(str1) != len(str2)):
    print("False")
else:
    for i in str1:
        if str1.count(i) == str2.count(i):
            i = 0
        else:
            i = 1
if (i == 0):
    print("true")
else:
    print("Falsea")