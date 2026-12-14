l=[]
print(len(l))
i=0
while(i<5):
    l.append(input("Enter a value: "))
    i+=1
print()
print(f"no of devices: {len(l)}")
print(l)
for item in l:
    print(item) 