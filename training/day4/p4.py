class prodcut:
    pcost=67
    def f1(self,pc):
        print("Current product cost is:", self.pcost)
        print("Updating product cost to:", pc)
        self.pcost=pc
obj=prodcut()
print("A: ",obj.pcost)
obj.f1(100)
print("C: ",obj.pcost)