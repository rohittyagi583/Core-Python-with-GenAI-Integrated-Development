dict={'K1':('D1','D2','D3'),'K2':[10,20,30],'K3':{'K1':'V1','K2':'V2'}}
print(dict.get('k1'))
for var in dict:
    print(var,end=" ")
    
print(dict.keys())
