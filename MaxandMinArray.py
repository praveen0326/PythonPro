from array import array

n = int(input("Enter number of elements: "))
arr = array('i')

for i in range(n):
    arr.append(int(input(f"Enter element {i+1}: ")))

max_val = arr[0]
min_val = arr[0]

for num in arr:
    if num > max_val:
        max_val = num
    if num < min_val:
        min_val = num

print("Maximum:", max_val)
print("Minimum:", min_val)