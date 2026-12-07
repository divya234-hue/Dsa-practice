def min_subarray_len(target, arr):
    left = 0
    window_sum = 0
    ans = float("inf")
    for right in range(len(arr)):
        window_sum += arr[right]
        while window_sum >= target:
            ans = min(ans, right-left+1)
            window_sum -= arr[left]
            left += 1
    return 0 if ans == float("inf") else ans
print(min_subarray_len(7, [2,3,1,2,4,3]))
