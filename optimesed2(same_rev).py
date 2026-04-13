def sorted_array(arr):
    n=len(arr)
    i,j=0,n-1
    res = [0]*n
    for k in reversed(range(n)):
        if arr[i]**2 > arr[j]**2:
            res[k] = arr[i]**2
            i = i + 1
        else:
            res[k] = arr[j]**2
            j = j - 1
    return res
print(sorted_array([-14,-1,0,3,10]))
#time complexity: O(n) because we are iterating through the input array once.       
# space complexity: O(n) because we are creating a new array to store the squares of the numbers in the input array.            