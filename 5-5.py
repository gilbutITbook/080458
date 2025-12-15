global _a = 1


def func_a():
    global_a = 10
    print(global_a)


func_a()
print(global_a) 
