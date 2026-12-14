hosts = []

c = 0
while c < 5:
    print(f'\nHost {c + 1}')
    host = {
        'Instance-Host': input('Enter instance host: '),
        'OS name': input('Enter OS name: '),
        'vm.cfg': input('Enter vm.cfg: '),
        'IPAddress': input('Enter IP address: '),
        'portNumber': input('Enter port number: ')
    }
    hosts.append(host)
    c = c + 1

print('\nList of dictionaries:')
for host in hosts:
    print(host)

hosts_by_field = {}
for field in hosts[0]:
    hosts_by_field[field] = []
    for host in hosts:
        hosts_by_field[field].append(host[field])

print('\nDictionary of lists:')
for field, values in hosts_by_field.items():
    print(f'{field}: {values}')