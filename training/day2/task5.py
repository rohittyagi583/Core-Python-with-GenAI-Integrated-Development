infra = (
    ('Linux', 'bash', 'root', '16Gb-RAM', 'i5'),
    ('OL5', 'KSH', 'userA', '8Gb-RAM', 'i3'),
    ('OL6', 'TCSH', 'userB', '8Gb-RAM', 'i7'),
)

infra = infra + (('OL7', 'BASH', 'userC', '16Gb-RAM', 'i5'),)

for os_name, shell, username, memory, cpu in infra:
    print(f"OS: {os_name}, Shell: {shell}, User: {username}, Memory: {memory}, CPU: {cpu}")