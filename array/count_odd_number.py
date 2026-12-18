nums = [1,2,3,5,9,7]
count = 0
for i in range(len(nums)):
    if nums[i] %2 != 0:
        count = count+1
print(count)