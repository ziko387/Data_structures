def binary_search(arr, target):
    orig = 0
    rem = len(arr)-1


    while orig <= rem:
         mid = (orig + rem) //2

         if arr[mid] == target:
            return mid
         elif arr[mid] < target:
            orig= mid + 1
         else:
            rem = mid - 1


        
        
    return -1  


nums = [1,3,5,7,9]
print(f"the value given is {binary_search(nums,7)}")