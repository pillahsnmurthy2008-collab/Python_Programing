x = input("Enter a number: ")

if x == "":
    print("Please enter a number")
else:
    n = int(x)
    f = 0
    i = 1

    while i <= n:
        if n % i == 0:
            f = f + i
        i = i + 1

    if f == 2 * n:
        print("Perfect Number")
    else:
        print("Not Perfect Number")
