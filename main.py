list = [1,2,3,4,1,4,3,2,1]
flag = 0
for i in list:
    count = 0
    for j in list:
        if i==j:
            count = count + 1
    if(count%2 == 0):
        pass
    else:
        print(f"The number occuring odd number of times is {i}")
        flag = 1
        break
if(flag == 0):
    print(f"No odd numbers occured in the loop.")
else:
    pass
#0
#1
#10
#11
#100
#101
#110
#111
#1000
# 4 = 100
# 7 = 111
# 8 = 1000