'''Selection Sort implementation'''

arr = [20,12,10,15,2]
print(arr)
for i in range(len(arr)):
    min = i
    #index = -1
    j = i+1
    while j<len(arr):
        if arr[j]<arr[min]:
            min = j
        j = j+1
    #swap
    # temp = arr[i]
    # arr[i] = arr[min]
    # arr[min] = temp
    arr[i], arr[min] = arr[min], arr[i]
print("Sorte array: ",arr)  