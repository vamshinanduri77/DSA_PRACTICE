
def monotonic_array(array):
    if (len(array)<2):
        return True
    increasing = decreasing = False
    for i in range(1, len(array)):  
        if array[i] > array[i - 1]:  
            increasing = True
        elif array[i] < array[i - 1]:  
            decreasing = True
        if increasing and decreasing:  
            return False
    return True
print(monotonic_array([1,1,1,2,3,2]))