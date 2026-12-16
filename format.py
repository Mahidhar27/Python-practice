Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#concatenation
a="py"
b="thon"
print(a+b)
python
a="python"
b="course"
print(a+" "+b)
python course
a="python"
b="full"
c="stack"
print(a+" "+b+" "+c)
python full stack
fname="ramu"
lname="raj"
print(fname+" "+lname)
ramu raj
print(fname.title()+" "+lname.title())
Ramu Raj
print((fname+" "+lname).title())
Ramu Raj
#formating
a=85.55
b=95.55
print(a+b)
181.1
print("The sum is",a+b)
The sum is 181.1
city="Hydrabad"
print("The city is",city)
The city is Hydrabad
#format
>>> a="ramu"
>>> b="raju"
>>> print("hello",a+b)
hello ramuraju
>>> print("hello {}{}".format(a,b))
hello ramuraju
>>> print("hello {} {}".format(a,b))
hello ramu raju
>>> print("hello {} hello{}".format(a,b))
hello ramu helloraju
>>> print("hello {}\nhello {}".format(a,b))
hello ramu
hello raju
>>> print("hello {}\thello {}".format(a,b))
hello ramu	hello raju
>>> print(("hello {}\thello {}".format(a,b)).title())
Hello Ramu	Hello Raju
>>> #fstring
>>> a="jhon"
>>> b="henry"
>>> print(f"hello {a}{b}")
hello jhonhenry
>>> a="tom"
>>> b="jerry"
>>> print(f"hello {a} {b}")
hello tom jerry
>>> print(f"hello {a} hello {b}")
hello tom hello jerry
>>> print((f"hello {a} hello {b}").title())
Hello Tom Hello Jerry
>>> a=89
>>> b=1
>>> print(f"The product is {a*b}")
The product is 89
>>> c=a*b
>>> print(c)
89
>>> print(f"The priduct is {c}")
The priduct is 89
