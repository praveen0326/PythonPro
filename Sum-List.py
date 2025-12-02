
n = int(input("Enter number of elements: "))
numbers = []

for i in range(n):
    numbers.append(int(input(f"Enter element {i+1}: ")))

total = 0
for num in numbers:
    total += num

print("Sum:", total)