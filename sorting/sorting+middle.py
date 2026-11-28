n = int(input("enter n anumber:"))
arr = list(map(int,input().split()))
arr.sort()
print(arr[n//2])