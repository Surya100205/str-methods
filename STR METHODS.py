Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#stringmethods
#len()
a="python"
len(a)
6
b="python course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1
#count
a="twinkle twinkle little star"
count(a)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count()
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a.count()
TypeError: count expected at least 1 argument, got 0
a.count("twinkle")
2
a.count("k")
2
a.count(t")
        
SyntaxError: unterminated t-string literal (detected at line 1)
a.count("t")
        
5
a.count(" ")
        
3
a.count(a)
        
1
a.count(t)
        
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a.count(t)
NameError: name 't' is not defined
#find a string
        
#find a string
        
a="python"
        
a[2]
        
't'
a.find("o")
        
4
b="hello"
...         
>>> b.find("l")
...         
2
>>> a[2:4]
...         
'th'
>>> b[2:4]
...         
'll'
>>> b.find("H")
...         
-1
>>> b.fimd("m")
...         
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    b.fimd("m")
AttributeError: 'str' object has no attribute 'fimd'. Did you mean: 'find'?
>>> b.find("m")
...         
-1
>>> #escape sequence
...         
>>> #n -> new lins
...         
>>> #\n -> new line
...         
>>> #\t -> tab space
...         
>>> a="name\nmobileno:\tmailid:
...         
SyntaxError: unterminated string literal (detected at line 1)
>>> a="name\nmobileno:\tmailid:"
...         
>>> print(a)
...         
name
mobileno:	mailid:
