# User inputs list elements
lst = []
n = int(input("Enter number of elements in list: "))
print("Enter the numbers:")
for i in range(n):
    num = int(input())
    lst.append(num)

# Count multiples of 1 to 9
multiples_count = {}
i = 1
while i <= 9:
    count = 0
    j = 0
    while j < len(lst):
        if lst[j] % i == 0:
            count += 1
        j += 1
    multiples_count[i] = count
    i += 1

print("Output:", multiples_count)
