import random
import time

print("Let's calculate the sum of several numbers!")
time.sleep(1.5)
input("Ready?")
time.sleep(1)
print("Countdown starts!")
for i in range(3, 0, -1):
    print(i)
    time.sleep(1)

s = []
z = random.randint(5, 8)
d = time.time()
for i in range(z):
    a = random.uniform(1.0, 15.5)
    a = round(a, 1)
    s.append(a)
    _ = input(str(a))
dd = time.time()
te = dd - d
te = round(te, 2)

h = 0
for i in s:
    h += i
h = round(h, 2)
a = float(input("Enter your answer: "))
if a == h:
    v = True
    print("Correct!")
else:
    v = False
    print("Wrong!")

print(f"Correct sum: {h}, Total time: {te} seconds")
if te <= 20:
    if v:
        print("Under 20 seconds?! Awesome!")
    else:
        print("Good timing, but wrong answer.")
else:
    if v:
        print("Too slow and true!Keep it.")
    else:
        print("Too slow and wrong!")
