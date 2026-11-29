Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #indexing
>>> #positive indexing
>>> fruits="Apple","Banana","Orange","Mango"
>>> fruits[0]
'Apple'
>>> fruits[1]
'Banana'
>>> fruits[2]
'Orange'
>>> fruits[3]
'Mango'
>>> name="python"
>>> name[0]+name[1]+name[2]+name[3]+name[4]+name[5]
'python'
>>> sentence="coding every day builds confidence"
>>> sentence[24]+sentence[25]+sentence[26]+sentence[27]+sentence[28]+sentence[29]+sentence[30]+sentence[31]+sentence[32]+sentence[33]
'confidence'
>>> sentence[17]+sentence[18]+sentence[19]+sentence[20]+sentence[21]+sentence[22]
'builds'
>>> sentence[13]+sentence[14]+sentence[15]
'day'
>>> sentence[7]+sentence[8]+sentence[9]+sentence[10]+sentence[11]
'every'
>>> sentence[0]+sentence[1]+sentence[2]+sentence[3]+sentence[4]+sentence[5]
'coding'
>>> #negative indexing
>>> colors="Red","Blue","Green","Yellow"
>>> colors[-4]
'Red'
>>> colors[-3]
'Blue'
>>> colors[-2]
'Green'
>>> colors[-1]
'Yellow'
>>> sentence="I am learning Python indexing"
>>> sentence[-8]+sentence[-7]+sentence[-6]+sentence[-5]+sentence[-4]+sentence[-3]+sentence[-2]+sentence[-1]
'indexing'
sentence[-15]+sentence[-14]+sentence[-13]+sentence[-12]+sentence[-11]+sentence[-10]
'Python'
sentence[-24]+sentence[-23]+sentence[-22]+sentence[-21]+sentence[-20]+sentence[-19]+sentence[-18]+sentence[-17]
'learning'
sentence[-27]+sentence[-26]
'am'
sentence[-29]
'I'
name="Data"
name[-4]+name[-3]+name[-2]+name[-1]
'Data'
