length = int(input("Enter the number of elements you want in a list:"))
list = []
for i in range(length):
    number = int(input("Enter the number you want to add in the list:"))
    list.append(number)
print(f"The list is {list}")
result = 0
for i in list:
    result = result ^ i
print(f"The number occuring odd number of times is {result}.")