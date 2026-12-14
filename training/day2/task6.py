devices = {} # empty dictionary
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  dname = input('Enter a device name:')
  dtype = input('Enter the device type:')
  devices[dname] = dtype # add device name as key and its type as value
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('Dictionary of devices:-')
for name, dtype in devices.items():
  print(f'{name}: {dtype}')
