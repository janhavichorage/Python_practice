print("printing block")
try:
    num=int(input("enter the number:"))
    result=100/num
    print("result",result)
except ValueError:
    print("please enter the valid number")
except ZeroDivisionError:
    print("cannot divide by zero")
else:
    print("program complete")
finally:
    print("this is python code")

