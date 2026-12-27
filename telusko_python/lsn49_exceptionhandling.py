a = 5
b = 2



try:
    print("open")
    print(a/b)
    a = int(input("Enter the number "))
    print(a)

except ZeroDivisionError as e:#only executes when it is error
    print("we cannot divide by zero",e)

except ValueError as e:#only executes when it is error
    print("Invalid input",e)

except Exception as e:#only executes when it is error
    print("Invalid Error",e)

finally:# executes in either cases
    print("close")
