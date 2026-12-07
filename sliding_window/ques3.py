arr = [2,34,5,6,67,11,22]
k = 2
window_sum = sum(arr[:k])
max_sum = window_sum
for i in range(k,len(arr)):
    window_sum += arr[i]
    window_sum -= arr[k-i]
    max_sum = max(max_sum,window_sum)
print(max_sum)
