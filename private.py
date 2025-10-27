# Write a program to create a class with following variables and methods - 1. Private variable named privateVar that contains an integer value 2. Create a private function privMeth that prints a message 3. Create a function hello that prints the value of privateVar 4. Create an object for the class and call all the functions.

class MyClass:
    def __init__(self):
        self.__privateVar = 50

    def __privateMeth(self):
        print("This is a private methord")

    def hello(self):
        print("The value of the private methord is : ", self.__privateVar)
        self.__privateMeth()

obj = MyClass()

obj.hello()
