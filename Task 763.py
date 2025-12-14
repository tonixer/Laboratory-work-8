filename = '763 text.txt'

with open(filename, 'r', encoding='utf-8') as file:
    num = file.read().strip()

user_num = input()
if user_num == num:
    print("found")
else:
    print("not found")