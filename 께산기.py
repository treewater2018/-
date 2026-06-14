num1=int(input("Please enter the first number: "))
num2=int(input("Please enter the second number: "))
op=input("Choose an operator(+, -, *, /, %):")
if op=="+":
         result=num1+num2
         print(f"The result is:{result}")
elif op=="-":
         result=num1-num2
         print(f"The result is:{result}")
elif op=="*":
         result=num1*num2
         print(f"The result is:{result}")
elif op=="/":
    if num2==0:
         print(f"Division by zero is not allowed.")
    else:
         result=num1/num2
         print(f"The result is:{result}")
elif op=="%":
    if num2==0:
         print(f"Division by zero is not allowed.")
    else:
         result=num1%num2
         print(f"The result is:{result}")
else:
    print("Sorry, that operation is not supported.")
        
