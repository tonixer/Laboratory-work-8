filename = '764 text.txt'
n = 0

with open(filename, 'r', encoding = 'utf-8') as file:
    for line in file:
        n += 1
        print(f"{n}:{line}")