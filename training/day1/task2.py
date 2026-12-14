Sname=input("Enter your shell name: ")
if Sname=="bash":
    profilename="/etc/bashrc"
elif Sname=="ksh":
    profilename="/etc/kshrc"
elif Sname=="csh":
    profilename="/etc/cshrc"
else:
    Sname="/bin/nologin"
    profilename="/etc/profile"
print(f'Shell name is : {Sname} and profile file is : {profilename}')
