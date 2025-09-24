a = int(input("Enter a number: "))

# Calculate number of odd numbers to print
if a % 2 == 0:
    n = a // 2
else:
    n = a // 2 + 1

i = 1
count = 0
while count < n:
    print(i, end=" ")
    i += 2
    count += 1
print()
