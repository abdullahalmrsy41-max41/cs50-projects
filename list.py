from cs50 import get_int
x = []
n = get_int("number of index: ")
for i in range(n):
    y = get_int("score: ")
    x.append(y)

print(f"Average: { sum(x)/len(x)}")
