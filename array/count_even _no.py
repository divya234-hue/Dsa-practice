nums = [1,2,4,6,8,10,5]
count = 0
for i in range(len(nums)):
    if nums[i] %2 == 0:
        count = count+1
print(count)
