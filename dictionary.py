Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict{}
a={"year":2026,"month":"dec"}
print(a)
{'year': 2026, 'month': 'dec'}
type(a)
<class 'dict'>
#keys()
a={"name":"john","course":"PFS"}
a.keys()
dict_keys(['name', 'course'])
#values()
a={"color":"red","food":"chicken"}
a.values()
dict_values(['red', 'chicken'])
#items()
a={"fruit":"aapple","sport":"criket"}
a.items()
dict_items([('fruit', 'aapple'), ('sport', 'criket')])
>>> #update()
>>> a={"name":"raju","place":"vijayawada"}
>>> print(a)
{'name': 'raju', 'place': 'vijayawada'}
>>> a.update({"course":"JFS"})
>>> a
{'name': 'raju', 'place': 'vijayawada', 'course': 'JFS'}
>>> #setdefault()
>>> a={"city":"hydrabad","course":"DA"}
>>> a.setdefault("name","ramu")
'ramu'
>>> a
{'city': 'hydrabad', 'course': 'DA', 'name': 'ramu'}
>>> #pop()
>>> a={"color":"black","food":"chickenbriyani"}
>>> a.pop("food")
'chickenbriyani'
>>> a
{'color': 'black'}
>>> a.setdefault("name","raju")
'raju'
>>> a
{'color': 'black', 'name': 'raju'}
>>> a.popitem()
('name', 'raju')
>>> a.get("color")
'black'
>>> a
{'color': 'black'}
>>> #copy,clear
>>> a={'name': 'siva sai', 'city': 'Vij', 'country': 'India'}
>>> b=a.copy()
>>> b
{'name': 'siva sai', 'city': 'Vij', 'country': 'India'}
>>> b.clear()
>>> b
{}
>>> len(a)
3
