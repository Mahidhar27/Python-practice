Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#slicing
#positive
#positive
sentence="Python makes it easy to access individual elements"
sentence[42:50]
'elements'
sentence[31:41]
'individual'
>>> sentence[24:30]
'access'
>>> sentence[21:23]
'to'
>>> sentence[16:20]
'easy'
>>> sentence[13:15]
'it'
>>> sentence[7:12]
'makes'
>>> sentence[0:6]
'Python'
>>> sentence[:6]
'Python'
>>> a="Data Analytics is interesting"
>>> a[:4]
'Data'
>>> a[5:14]
'Analytics'
>>> a[18:29]
'interesting'
>>> #negative
>>> a="python programming"
>>> a[-18:-12]
'python'
>>> a[-10]
'r'
>>> a[-10:]
'rogramming'
>>> a[-11:]
'programming'
>>> a[::2]
'pto rgamn'
>>> a[::-1]
'gnimmargorp nohtyp'
>>> sentence[::4]
'Poa e asnilet'
>>> sentence[::-1]
'stnemele laudividni ssecca ot ysae ti sekam nohtyP'
