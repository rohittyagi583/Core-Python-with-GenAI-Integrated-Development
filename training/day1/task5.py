n=input("Enter a number: ")
if n.isdigit():
    n=int(n)
    n=n*n
    print(n)
else:
    print("Input string is not a number")
