Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Operators
#Arthematics
x=22
y=44
print(x+y)
66
print(x-y)
-22
print(x*y)
968
print(x//y)
0
print(x/y)
0.5
print(x**y)
116572995441436549620289361494791139391860487905922101805056
print(x%y)
22

#Assignment
a=40
b=50
a+=b
a
90
a-=b
a
40
a*=b
a
2000
a*=10
a
20000
a**=2
a
400000000
a//=4
a
100000000
a/=2
a
50000000.0
a%=3
a
2.0

#Comparision
a=200
b=400
a>b
False
a<b
True
b>a
True
a!=b
True
a<=b
True
a>=b
False
a==b
False

#Logical
a=400
b=100
a<b and a>b
False
b<a and a>b
True
a>=b and b<=a
True
a!=b and a==b
False
True
True
not True
False
not False
True

#Identify
a=335
type(a) is int
True
type(a) is not int
False
type(a) is float
False
type(a) is not float
True
b=33.55
type(a) is int
True
type(b) is int
False
type(b) is float
True
City="VIJYAWADA"
type(city) is str
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    type(city) is str
NameError: name 'city' is not defined. Did you mean: 'City'?
type(City) is str
True
a=4j+4
type(a) is int
False
>>> type(a) is not float
True
>>> type(a) is complex
True
>>> 
>>> #Membership
>>> a=10,20,30,40,50,60,70,80,90,100
>>> 50 in a
True
>>> 65 in a
False
>>> 77 not in a
True
>>> "VIJAWADA" not in a
True
>>> 
>>> #Bitwise
>>> a=4
>>> b=8
>>> bin(4)
'0b100'
>>> bin(8)
'0b1000'
>>> a&b
0
>>> a|b
12
>>> a~b
SyntaxError: invalid syntax
>>> ~a
-5
>>> ~b
-9
>>> a^b
12
>>> a<<b
1024
>>> a>>b
0
