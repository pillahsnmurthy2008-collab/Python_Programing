def average(n):
    return sum(n)/len(n)
num=list(map(int,input().split()))
print(num)
avg=average(num)
print("Average of the numbers is:",avg)