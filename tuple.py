Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #tuple
>>> a=(5,4.5,"python",4+6j,True,False)
>>> print(a)
(5, 4.5, 'python', (4+6j), True, False)
>>> type(a)
<class 'tuple'>
>>> len(a)
6
>>> a.count(True)
1
>>> a.index(False)
5
>>> a = (10, 20, 10, 30, 10, 40)
>>> print(a.count(10))
3
>>> print(a.index(30))
3
>>> a = (10, 20, 30)
>>> b = (40, 50, 60)
>>> type(a)
<class 'tuple'>
>>> type(b)
<class 'tuple'>
>>> c=a+b
>>> c
(10, 20, 30, 40, 50, 60)
>>> a=(10,20,30,40,50)
>>> type(a)
<class 'tuple'>
>>> print(10 in a)
True
>>> len(a)
5
>>> a=(10,10,20,30,10,40,10)
>>> a.count(10)
4
