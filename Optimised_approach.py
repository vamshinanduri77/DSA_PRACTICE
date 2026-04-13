
def sorted_squares(arr):
    n=len(arr)
    res=[0]*n
    left=0
    right=n-1
    while left<right:
        if abs(arr[left])>abs(arr[right]):
            res[right]=arr[left]**2
            left=left+1
        else:
            res[right]=arr[right]**2
            right=right-1
    return res
print(sorted_squares([-4,-1,0,3,10]))
#time complexity: O(n) because we are iterating through the input array once.
#space complexity: O(n) because we are creating a new array to store the squares of the numbers in the input array. 
