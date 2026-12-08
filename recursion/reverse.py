def reverse(arr,left,right):
    # base case
    if left >= right:
        return arr
    #swapping 
    arr[left],arr[right] = arr[right],arr[left]
    #recursive call
    return reverse(arr,left+1,right-1)
arr = [1,2,3,4,5,6,7,7]
print(reverse(arr,0,len(arr)-1))