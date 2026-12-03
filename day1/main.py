from pathlib import Path 
from collections import Counter

cnt = Counter()
num_list = []

filepath = Path(__file__).parent / "AOC_Day1.txt"

with open(filepath, 'r') as fh:
    for line in fh:
        num_list.append(int(line))

for count in num_list:
    cnt[count] += 1

top3 = dict(cnt.most_common(3))
top3 = list(top3.keys())
print(top3[0]*top3[1]*top3[2])

bottom3 = list(dict(cnt.most_common()[-3:len(cnt)]).keys())
print(bottom3[0]*bottom3[1]*bottom3[2])