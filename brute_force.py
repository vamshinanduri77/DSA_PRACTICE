'''You are given an array of Integers in which each subsequent value is not less than the previous value. Write a function that takes this array as an input and returns a new array with the squares of each number sorted in ascending order.'''

def sorted_squares(arr):
    n=len(arr)
    res = [0]*n
    for i in range(n):
        res[i]=(arr[i]**2)
    res.sort()
    return res
print(sorted_squares([-4,-1,0,3,10]))

#time complexity: O(nlogn) because of the sort function(n is the length of the input array) o(n)+O(nlogn) = O(nlogn)
#space complexity: O(n) because we are creating a new array to store the squares of the numbers in the input array.