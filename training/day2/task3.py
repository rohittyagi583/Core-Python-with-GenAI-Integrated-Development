tuple=('101,raj,sales,pune,1000','102,amit,marketing,mumbai,2000','103,rahul,finance,delhi,3000','104,sneha,hr,bangalore,4000','105,anil,it,chennai,5000')
total=0
for record in tuple:
    eid,ename,edept,ecity,ecost=record.split(',')
    print(f"Employee ID: {eid}, Name: {ename.title()} City: {ecity.upper()}")
    total=total+int(ecost)
print(f"Total Cost: {total}")


config_Files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')
tv = list(config_Files)
removed_file = tv.pop(1)
tv.append('C:\\win32\\f1.cfg')
tv[1] = '/etc/hosts'
config_Files = tuple(tv)
print(config_Files)