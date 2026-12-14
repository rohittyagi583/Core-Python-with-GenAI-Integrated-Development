pinn=2341
c=0
max=3
while(c<max):
    pin=int(input("Enter your pin: "))
    c=c+1
    if pin==pinn:
        print("Correct pin")
        break
if pin!=pinn:
    print("pin is blocked")