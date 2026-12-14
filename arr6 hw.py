arr = list(map(int, input("Enter array: ").split()))
total = sum(arr)
print("Array Sum:", total)

left = 0
for i in range(len(arr)):
    if left == total - left - arr[i]:
        print("Equilibrium:", i)
    left += arr[i]

for i in range(len(arr)):
    for j in range(i, len(arr)):
        print(arr[i:j+1])

target = int(input("Enter target: "))
found = False

for i in range(len(arr)):
    s = 0
    for j in range(i, len(arr)):
        s += arr[j]
        if s == target:
            print("Target found:", arr[i:j+1])
            found = True
            break
    if found:
        break

if not found:
    print("Target not found")