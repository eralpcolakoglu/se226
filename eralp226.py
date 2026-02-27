#problem1
import math

name=input("What is your name?")
print("hello "+name)
id=input("What is your id?")
print("your id is "+id)
#problem 2

num=int(input("enter number "))
hour=num//3600

remaining_seconds = num % 3600
minutes =num//60
seconds=num%60
print("the " + str(num) + " seconds is " +
      str(hour) + " hours " +
      str(minutes) + " minutes " +
      str(seconds) + " seconds")
#problem 3
x1=int(input("enter x1 "))
x2=int(input("enter x2 "))
y1=int(input("enter y1 "))
y2=int(input("enter y2 "))

distance=math.sqrt((x1-x2)**2+(y1-y2)**2)
print(distance)
#problem4
print("*******\n *****\n  ***\n   *")


