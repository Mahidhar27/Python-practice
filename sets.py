Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#sets{}
a={5,5.5,"python",2+7j,True,False}
print(a)
{False, True, 'python', 5, 5.5, (2+7j)}
type(a)
<class 'set'>
#add()
a={10,20,30,40,50}
print(a)
{50, 20, 40, 10, 30}
a.add(60)
a
{50, 20, 40, 10, 60, 30}
b={"python","java","c"}
a.add("c++")
a
{50, 20, 'c++', 40, 10, 60, 30}
b.add("c++")
b
{'python', 'c', 'java', 'c++'}
#issubset()
a={10,20,30,40,50,60}
b={30,40,50}
a.issubset(b)
False
b.issubset(a)
True
#issuperset()
a={10,20,30,40}
b={40,50,60,70,80,90}
b.issuperset(a)
False
a.issuperset(b)
False
c={10,20,30,40}
d={20,40,30,50,60,70}
d.issuperset(c)
False
a={10,20,30,40,50,60,70,80,90,}
b={20,40,60,80}
a.issuperset(b)
True
#union()
a={10,20,30,40,50}
b={30,20,60,70}
a.union(b)
{70, 40, 10, 50, 20, 60, 30}
#intersection()
a={1,3,5,7,9}
b={2,4,7,1}
a.intersection(b)
{1, 7}
#difference()
a={1,3,4,5,6,7,8}
b={2,4,6,7,0,3}
a.difference(b)
{8, 1, 5}
b.difference(a)
{0, 2}
a
{1, 3, 4, 5, 6, 7, 8}
#update()
a={1,3,5,7,9}
b={2,3,4,5,6}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 9}
#symmetric_difference()
a={1,2,3,4,5,6,7}
b={5,6,7,8,9,10,11}
a.symmetric_difference(b)
{1, 2, 3, 4, 8, 9, 10, 11}
#difference_update()
a={2,3,4,5,6,7}
b={1,2,3,4,5,6,7}
a.difference_update(b)
a
set()
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7}
a.add(8)
a
{8}
b
{1, 2, 3, 4, 5, 6, 7}
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7}
#intersection_update()
a={1,3,5,7,9}
b={1,2,3,4,5,6}
a.intersection_update(b)
a
{1, 3, 5}
#symmetric_difference_update()
a={10,20,30,40,50}
b={40,50,60,70,80}
a.symmetric_difference_update(b)
a
{80, 20, 70, 10, 60, 30}
#copy()
>>> a={10,20,30,40,50}
>>> b=a.copy()
>>> b
{50, 20, 40, 10, 30}
>>> #pop()
>>> a={10,30,50,70,90}
>>> a.pop()
50
>>> a.pop(10)
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    a.pop(10)
TypeError: set.pop() takes no arguments (1 given)
>>> #remove()
>>> a={10,20,30,40,50}
>>> a.remove(20)
>>> a
{50, 40, 10, 30}
>>> #discard()
>>> a={11,22,33,44,55,66,77,88,99}
>>> a.discard(77)
>>> a
{33, 66, 99, 11, 44, 22, 55, 88}
>>> #clear()
>>> a={111,333,555,777,999}
>>> a.clear()
>>> a
set()
>>> #isdisjoint()
>>> a=10,20,30,40,50}
SyntaxError: unmatched '}'
>>> a={10,20,30,40,50}
>>> b={60,70,80,90,100}
>>> a.isdisjoint(b)
True
>>> #len()
>>> a={1,2,3,4,5,6,7,8,9,0}
>>> len(a)
10
