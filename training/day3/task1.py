# Step 1: Create an empty dict
netcfg = {}

# Step 2: Read networks.cfg line by line and split on '='
with open('networks.cfg', 'r') as f:
    for line in f:
        line = line.strip()
        if line and "=" in line:          # ignore blank lines
            key, value = line.split("=", 1)
            netcfg[key.strip()] = value.strip()

# Step 3: Display original dict
print("Original Config:")
for k, v in netcfg.items():
    print(f"{k} = {v}")

# Step 4: Update existing keys
netcfg["onboot"] = "true"
netcfg["bootproto"] = "static"

# Step 4: Add new keys
netcfg["IPADDR"] = "10.20.30.40"
netcfg["PREFIX"] = "24"
netcfg["DOMAIN"] = "example.com"
netcfg["DNS1"] = "122.344.55.55"
netcfg["DNS2"] = "333.444.23.44"

# Step 5: Display updated dict
print("\nUpdated Config:")
for k, v in netcfg.items():
    print(f"{k} = {v}")

# Step 6 & 7: Write updated dict to new_networks.cfg (INI format)
with open('new_networks.cfg', 'w') as f:
    for k, v in netcfg.items():
        f.write(f"{k}={v}\n")

print("\nnew_networks.cfg file created successfully.")
