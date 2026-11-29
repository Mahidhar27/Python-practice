Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string methods
#len()
a="Hello"
len(a)
5
a="Python"
len(a)
6
a="I am learning Python"
len(a)
20
a="Python is easy to learn"
len(a)
23
a="Practice makes perfect"
len(a)
22
#count()
a="banana"
a.count("a")
3
a.count("n")
2
a="artificial intelligence"
a.count("a")
2
a.count("i")
5
a="google"
a.count("o")
2
#find()
a="programming"
a.find("g")
3
a.find("i")
8
a="apple"
a.find("p")
1
a.find("s")
-1
#escape sequence
a="name\nmobileno\tmailid\naddress"
print(a)
name
mobileno	mailid
address
a="name:Sai\nmobileno:91XXXXXX99\tmailid:sai@gmail.com\naddress:Vijayawada"
print(a)
name:Sai
mobileno:91XXXXXX99	mailid:sai@gmail.com
address:Vijayawada
b="STUDENTNAME:\nFATHERNAME:\nMOTHERNAME:\nDOB:\nAGE:\nMALE:\nFEMALE:\nMOBILENO:\nEMAIL:\n
SyntaxError: unterminated string literal (detected at line 1)
b="STUDENTNAME:\nFATHERNAME:\nMOTHERNAME:\nDOB:\nAGE:\nMALE:\nFEMALE:\nMOBILENO:\nEMAIL:\nADDRESS:\n"
print(b)
STUDENTNAME:
FATHERNAME:
MOTHERNAME:
DOB:
AGE:
MALE:
FEMALE:
MOBILENO:
EMAIL:
ADDRESS:

b="STUDENTNAME:Ravi\nFATHERNAME:Ragharao\nMOTHERNAME:Lakshmi\nDOB:01-01-2001\nAGE:25\nMALE:Y\nFEMALE:N\nMOBILENO:88XXXXXX77\nEMAIL:ravi@gmail.com\nADDRESS:Nellore\n"
print(b)
STUDENTNAME:Ravi
FATHERNAME:Ragharao
MOTHERNAME:Lakshmi
DOB:01-01-2001
AGE:25
MALE:Y
FEMALE:N
MOBILENO:88XXXXXX77
EMAIL:ravi@gmail.com
ADDRESS:Nellore

#replace()
a="I love Java programming"
a.replace("love","am learning")
'I am learning Java programming'
a
'I love Java programming'
b=a.replace("love","am learning")
b
'I am learning Java programming'
a="Java is my favourite language"
b=a.replace("Java","Python")
b
'Python is my favourite language'
#upper()
a="python"
a.upper()
'PYTHON'
a="python is easy to understand"
a.upper()
'PYTHON IS EASY TO UNDERSTAND'
a="I AM LEARNING PYTHON"
a.lower()
'i am learning python'
#capitalize
a="i want to improve my skills"
a.capitalize()
'I want to improve my skills'
#title
a="artificial intelligence is growing"
a.title()
'Artificial Intelligence Is Growing'
a="i am learning data analytics"
a.title()
'I Am Learning Data Analytics'
#isupper
#islower
#isdigit
#isalpha
a="i want to improve my skills"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
False
a="Python"
a.isalpha()
True
a.isupper()
False
a.islower()
False
a="DATA"
a.isupper()
True
a.islower()
False
a.isalpha()
True
a="123"
a.isdigit()
True
a="welcome to codegnan institute"
a.startswith("w")
True
a.endswith("e")
True
a.strip()
'welcome to codegnan institute'
>>> a.lstrip()
'welcome to codegnan institute'
>>> a.rstrip()
'welcome to codegnan institute'
>>> a="    I want to learn Python and SQL    "
>>> a.strip()
'I want to learn Python and SQL'
>>> a.lstrip()
'I want to learn Python and SQL    '
>>> a.rstrip()
'    I want to learn Python and SQL'
>>> #split
>>> a="banana is a fruit"
>>> a.split()
['banana', 'is', 'a', 'fruit']
>>> a="data analytics"
>>> a.split()
['data', 'analytics']
>>> #join
>>> a="pineapple","juice"
>>> " ".join(a)
'pineapple juice'
>>> a="Learning","never","stops"
>>> " ".join(a)
'Learning never stops'
>>> a="Programming","is","fun"
>>> "k".join(a)
'Programmingkiskfun'
>>> a="python"
>>> "k
SyntaxError: unterminated string literal (detected at line 1)
>>> "k".join(a)
'pkyktkhkokn'
>>> a="banana apple mango"
>>> ",".join(a)
'b,a,n,a,n,a, ,a,p,p,l,e, ,m,a,n,g,o'
>>> a="red","green","blue"
>>> ",".join(a)
'red,green,blue'
