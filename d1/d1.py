from collections import Counter

with open(r"advent-of-code\d1\input.txt", 'r') as f:
    lst = f.readlines()
    for i in range(len(lst)):
        lst[i] = lst[i].replace('\n', '')

counter = Counter(lst)
print(894*509*606)