with open('countries.txt', 'r') as file:
    content = file.read()
    file_lines = content.splitlines()
for i in range(1,2, 1):
    for line in file_lines:
        print(f"{i} {line}")
        i += 1
    
    