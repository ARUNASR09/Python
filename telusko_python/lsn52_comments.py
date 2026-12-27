from time import sleep
from threading import *
#single line comment
# we need to use # for multi line comments 

#we can use triple quotes for documentation 
class Hello(Thread):
    def run(self):
        for i in range(0,5):
            print("Hello")
            sleep(1)

class Hi(Thread):
    def run(self):
        for i in range(0,5):
            print("Hi")
            sleep(1)
