arr = [2,4,1,5,7,8,9,2,1,6]
k = 3
window_sum = sum(arr[:k]) #sum of first window
max_sum = window_sum
for i in range(k,len(arr)):
    window_sum += arr[i] # new element add
    window_sum -= arr[i-k] # old elemet remove
    max_sum = max(max_sum,window_sum)
print(max_sum)
