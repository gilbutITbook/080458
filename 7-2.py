import random 


print("인수 1개")
for i in range(10):
    print(random.randrange(5))


print("인수 2개")
for i in range(10):
    print(random.randrange(5, 10))


print("인수 3개")
for i in range(10):
    print(random.randrange(1, 10, 3)) 
