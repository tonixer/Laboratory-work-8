filename = '794 text.txt'
filename_2 = '794 file.txt'
with open(filename, 'r', encoding='utf-8') as file:
    text = file.read()

text = text.split()
words = {}

for word in text:
    if word in words:
        words[word] += 1
    else:
        words[word] = 1

with open(filename_2, 'w', encoding='utf-8') as file:
    for word, count in words.items():
        file.write(f"{word}: {count}\n")

