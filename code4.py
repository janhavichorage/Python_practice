age=15
try:
    if age<18:
        raise ValueError("age  is not valid")
except ValueError as e:
    print("Error:",e)
else:
    print("access granted")