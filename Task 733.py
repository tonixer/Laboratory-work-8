filename = '733 text.txt'

with open(filename, 'r', encoding='utf-8') as file:
    text = file.read()

print(text[::-1])
