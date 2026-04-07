import math
n=int(input())
root=int(math.sqrt(n))
if root*root==n:
    print('Perfect Square')
else:
    print('Not a Perfect Square')