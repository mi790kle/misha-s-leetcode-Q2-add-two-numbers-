import random

l1 = []
l2 = []
for i in range(5):
    l1.append(random.randint(1,10))
    l2.append(random.randint(1,10))
while True:
    if l1[-1] == 0:
        l1.pop(-1)
        continue
    elif l2[-1] == 0:
        l2.pop(-1)
        continue
    break
print(l1)
print(l2)
num_l1 = "".join(map(str, l1))[::-1]
num_l2 = "".join(map(str, l2))[::-1]
print(num_l1)
print(num_l2)
num_l1 = int(num_l1)
num_l2 = int(num_l2)
_answer = str(num_l1 + num_l2)
print(_answer)
l_a = list(map(int, _answer))[::-1]
print(l_a)