try:
    num=int(input("enter a number:"))
    result=100/num
    print("result:",result)
except ValueError:
    print("please enter valid number")
except ZeroDivisionError:
    print("you cannot divide by zero")