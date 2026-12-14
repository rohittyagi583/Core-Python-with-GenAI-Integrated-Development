with open('emp.csv','r') as fobj:
    r=fobj.readlines()
    for var in r:
        print(var.strip())

def findstr(keyword, filename):
    results = []
    with open(filename, 'r') as f:
        for line in f:
            if keyword in line:
                results.append(line.strip())
    return results
print('\n')
print(findstr('sales', 'emp.csv'))