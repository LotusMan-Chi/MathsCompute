import random
import time

a = random.randint(1, 10)
b = random.randint(1, 10)
c = random.randint(1, 10)
d = random.randint(1, 10)

print(f"({a}x+{b})({c}x+{d})")
time.sleep(0.2)
print("Enter the coefficients!")
st = time.time()
answer = list(map(int, input("Your answer: ").split()))
la = time.time()

run_time = round(la - st, 2)

true_answer = [a*c, a*d + b*c, b*d]
if answer == true_answer:
    print(f"Correct! Time: {run_time} seconds")
else:
    print(f"Wrong! Time: {run_time} seconds")
