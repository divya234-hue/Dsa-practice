nums = [1,1,1,1,3,4,5,6,2,1,1,2,2,2,4,5,6]
freq = {}
for num in nums:
    if num in freq:
        freq[num] +=1
    else:
        freq[num] =1
print(freq)