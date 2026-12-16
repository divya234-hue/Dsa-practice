class Solution:
    def selction(self,n):
        arr = [10,20,40,2,50,80,45]
        n = len(arr)
        for i in range(n):
            min_index = i
            for j in range(i+1,n):
                if arr[j]<arr[min_index]:
                    min_index = j
            temp = arr[i]
            arr[i] = arr[min_index]
            arr[min_index] = temp
        print(arr)