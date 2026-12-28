
def updatefunc(func):
    def wrapper(*args,**kwargs):
        print("begun")
        func()
        print("end")
    return wrapper()

@updatefunc
def greet():
    print("hello world")

@updatefunc
def greet1():
    print("hello india")

greet()
greet1()