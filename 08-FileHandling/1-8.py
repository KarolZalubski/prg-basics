with open("pets.txt") as file:
    content = file.read()
file_lines = content.splitlines()
number = 0
jajka = content.split()
for list in jajka:
    number += 1
    
print(number)