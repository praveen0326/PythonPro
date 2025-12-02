from array import array

n = int(input("Enter number of elements: "))

arr = array('i')

for i in range(n):
    arr.append(int(input(f"Enter element {i+1}: ")))

total = 0
for num in arr:
    total += num

print("Sum:", total)