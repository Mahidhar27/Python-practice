Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#concatenation
a="Hello"
b="Python"
print(a+b)
HelloPython
print(a+" "+b)
Hello Python
name="Mahidhar"
course="Data Analytics"
print("My name is"+name)
My name isMahidhar
print("I am learing"+course)
I am learingData Analytics
fname="Mahidhar"
lname="Purilla"
print(fname+" "+lname)
Mahidhar Purilla
fname="Raju"
lname="ch"
print(fname+" "+lname.title())
Raju Ch
print((fname+" "+lname).title())
Raju Ch
#formating
state="AP"
print("State is",state)
State is AP
a=44
b=45
print(a+b)
89
print("The sum is",a+b)
The sum is 89
#format
name="Mahidhar"
print("My name is {}".format(name))
My name is Mahidhar
name="Mahidhar"
age=22
course="Data Analytics"
print("My name is {} and my age is {}".format(name,age))
My name is Mahidhar and my age is 22
print("My course is {}".format(course))
My course is Data Analytics
#fstring
name="Mahidhar"
print(f"My name is {name}")
My name is Mahidhar
KeyboardInterrupt
name="Mahidhar"
age=22
course="Data Analytics"
print(f"My name is {name}, my age is {age}, and I am learning {course}")
My name is Mahidhar, my age is 22, and I am learning Data Analytics
a="hello"
b="world"
print(f"say {a}{b})
      
SyntaxError: unterminated f-string literal (detected at line 1)
>>> print(f"say {a}{b}")
...       
say helloworld
>>> print(f"say {} {}")
...       
SyntaxError: f-string: valid expression required before '}'
>>> print(f"say {a} {b}")
...       
say hello world
>>> print(f"say {a} say {b}")
...       
say hello say world
>>> print((f"say {a} say{b}").title())
...       
Say Hello Sayworld
>>> a=10
...       
>>> b=30
...       
>>> c=a*b
...       
>>> c
...       
300
>>> print("product is {}".format(a,b))
...       
product is 10
>>> print("product is {}".format(a*b))
...       
product is 300
>>> print(f"product is {a*b}")
...       
product is 300
>>> print("product is {c}")
...       
product is {c}
>>> print(f"product is {c}")
...       
product is 300
