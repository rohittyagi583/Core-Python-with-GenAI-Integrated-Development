import time
class vendor:
    def __init__(self,Name,GST):
        self.Name = Name
        self.GST = GST
        print(f'Vendor {self.Name} enrollment is done')
    def billing(self,pName,pQty=0,pCost=0.0):
        self.pName = pName
        self.pQty = pQty
        self.pCost = pCost
        self.total = self.pCost * self.pQty
        self.tax = self.total * 0.18
        self.gs = self.total + self.tax
        s1=f'{self.Name}\t{self.GST}\t{self.pName}\t{self.pQty}'
        s2=f'\t{self.pCost}\t{self.total}\t{self.gs}'
        s3=f'\t{time.ctime()}\n\n'
        with open('vendor_prods.log','a') as wobj:
            wobj.write(s1+s2+s3)
vobj1 = vendor('Vendor2','GST124')
vobj1.billing('pC',5,4321)