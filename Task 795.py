key = [
    'A', 'A', 'B', 'B', 'C', 'C', 'D', 'D', 'A', 'B',
    'C', 'D', 'A', 'B', 'C', 'D', 'A', 'B', 'C', 'D'
]

filenames = ['795 text_1.txt', '795 text_2.txt']

for name in filenames:
    answers = open(name).read().split()
    wrong = [i + 1 for i, ans in enumerate(answers) if ans != key[i]]
    score = 20 - len(wrong)

    print("You passed" if score >= 15 else "You failed")
    print("Correctly answerd question is", score)
    print("Incorrectly answerd question is", len(wrong))
    print("Wrong answers", *wrong)