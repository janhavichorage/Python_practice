class MyCustomException(Exception):
    pass
age=15
try:
    
    if age<18 :
        raise MyCustomException("age is not valid")
#except MyCustomException as e:
    #print("Error:",e)

finally:
    print("code complted")