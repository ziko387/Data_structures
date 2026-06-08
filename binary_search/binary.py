def binary_search(arr, target):
    orig = 0
    rem = len(arr) -1


    while orig <= rem:
        mid = (orig + rem) //2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            orig = mid + 1
        else:
            rem = mid - 1

    return -1


        


nums = [2,3,6,8,10,11,16,18,22,27,30]
print(f"the value given is {binary_search(nums,18)}")
        










