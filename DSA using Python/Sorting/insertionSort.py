'''Insertin Sort implementation'''

'''Algorithm:
Start from the second element (index 1) because a single element is trivially sorted.
Compare it with elements before it and insert it in the correct position.
Repeat this process for all elements.''' 

#Sort the List [5,3,8,6,2] in ascending order using insertion sort
arr = [5,3,8,6,2]
print(arr)
for i in range(1,len(arr)):
    key = arr[i]
    j = i-1
    while j>=0 and arr[j]>key:
        arr[j+1]=arr[j]
        j=j-1
    arr[j+1]=key
print("Sorted Array")
print(arr)