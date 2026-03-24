list = [1,2,3,4,1,4,3]
result = 0
for i in list:
    result = result ^ i
print(f"The number occuring odd number of times is {result}.")