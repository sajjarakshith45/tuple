Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> #tuple()
>>> 
>>> a=(4,5.3,"python",8+9j,True,False)
>>> print(a)
(4, 5.3, 'python', (8+9j), True, False)
>>> type(a)
<class 'tuple'>
>>> 
>>> #count
>>> a.count(8+9j)
1
>>> len(a)
6
>>> 
>>> #index
>>> a.index("python")
2
