print('enter a number')
total=0
n=int(input())
for i in range(1,n):
    if n%i==0:
        total +=i
if total==n:
    print('Perfect Number')     
else:
    print('Not a Perfect Number')   