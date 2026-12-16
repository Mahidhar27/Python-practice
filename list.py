Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#list
a=[3,9.9,"Tom",3+4j,True,False]
print(a)
[3, 9.9, 'Tom', (3+4j), True, False]
type(a)
<class 'list'>
#append()
a=["python","java","c"]
a.append("c++")
a
['python', 'java', 'c', 'c++']
#extend()
a=["python","java","c","c++"]
a.extend(["html","css","js"])
a
['python', 'java', 'c', 'c++', 'html', 'css', 'js']
#insert()
a=["apple","carrot","mango"]
a.insert(1,"grapes")
a
['apple', 'grapes', 'carrot', 'mango']
a.insert(3,"banana")
a
['apple', 'grapes', 'carrot', 'banana', 'mango']
#index()
a=["python","java","c","c++"]
a.index("c++")
3
a.index("java")
1
#sort()
a=["red","green","blue","black","orange","crime"]
a.sort()
a
['black', 'blue', 'crime', 'green', 'orange', 'red']
a=[1,25,3,18,4,15,20,15]
a.sort()
a
[1, 3, 4, 15, 15, 18, 20, 25]
#reverse()
a=["india","uk","usa","china","indonesia","japan","nepal","africa"]
a.reverse()
a
['africa', 'nepal', 'japan', 'indonesia', 'china', 'usa', 'uk', 'india']
b=[10,9,8,7,6,5,4,3,2,1]
b.reverse()
>>> b
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
>>> #pop()
>>> a=["red","green","blue","black","orange","crime"]
>>> a.pop()
'crime'
>>> a.pop(3)
'black'
>>> #remove()
>>> a=["red","green","blue","black","orange","crime"]
>>> a.remove("green")
>>> aa
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    aa
NameError: name 'aa' is not defined. Did you mean: 'a'?
>>> a
['red', 'blue', 'black', 'orange', 'crime']
>>> #copy()
>>> a=["india","uk","usa","china","indonesia","japan","nepal","africa"]
>>> b=a.copy()
>>> b
['india', 'uk', 'usa', 'china', 'indonesia', 'japan', 'nepal', 'africa']
>>> #clear()
>>> a=["python","java","c","c++"]
>>> a.clear()
>>> a
[]
>>> #len()
>>> a=["india","uk","usa","china","indonesia","japan","nepal","africa"]
>>> len(a)
8
>>> a.count("uk")
1
>>> a.index("china")
3
