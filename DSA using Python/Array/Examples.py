'''Contents
1. find biggest number in an array
2. Learning time complexity for give code
3. Product of Array Except Self
4. Counting Maximum consecutive ones in a given array
5. Array Rotation
'''

# #find biggest number in an array
# def findbiggestNumber(sampleArray): #[5,7,9,2,3,4] =================> O(1)
#     biggestNumber = sampleArray[0] #At first biggestNumber = 5 =====> O(N)
#     for index in range(1,len(sampleArray)): # ======================> O(1) 
#         if sampleArray[index] > biggestNumber: # ===================> O(1)
#             biggestNumber = sampleArray[index] # ===================> O(1)
#     print(biggestNumber) # =========================================> O(1)
# 
# sampleArray = [5,7,9,2,3,4]
# findbiggestNumber(sampleArray)
# 
# # Overall time complexity =====> O(1)+O(1)+O(1)+O(1)+O(N) = O(N)

# #Learning time complexity
# def foo(array):
#     sum = 0 # =======================> O(1)
#     product = 1 # ===================> O(1)
# 
#     for i in array: # ===============> O(N)
#         sum += i # ==================> O(1)
# 
#     for i in array: # ===============> O(N)
#         product *= i # ==============> O(1)
#     print("Sum = "+str(sum)+", Product = "+str(product)) # =============> O(1)
#     # Overall time complexity =====> O(N)

# #Product of Array Except Self
# #i/p=[1,2,3,4] o/p=[24,12,8,6]
# arr=[1,2,3,4]
# val=0
# arr1=''
# for i in range(0,5):
#     for j in range(0,5):
#         if i==j:
#             continue
#         else:
#             val *= arr[i]
#     arr1.append(val)
# print(arr1)

# #Maximum consecutive ones
# arr = [1,1,0,1,1,1,0,1,1,1,1]
# count = 0
# max_count = 0
# for i in arr:
#     if i == 1:
#         count += 1
#         max_count = max(max_count, count) #update max if needed
#     else:
#         count = 0 #reset count
# print(max_count)

# Array Rotation
arr = [1,2,3,4,5]
d = 2
n = len(arr)
for i in range(d):
    last = arr[n - 1]
    for j in range(n - 1, 0, -1):
        arr[j] = arr[j - 1]
    arr[0] = last
print(arr)