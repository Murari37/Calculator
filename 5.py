import re 
s="Ganesh is bad boy"
a=re.search("reddy1",s)
if a:
    print("found")
else:
    print("not found")

b=re.match("bad",s)
if b:
    print("match at beginning")
else:
    print("not match")

d="digits are 98632563 and 889 and 8569321478 and 695832"
c=re.findall("\d",d)
print(c)
e=re.findall("\d{10}",d)
print(e)
f=re.findall("\w",d)
print(f)
g=re.findall("\W",d)
print(g)

h=re.sub("bad","good",s)
print(h)
h1=re.sub("bad","good",s)
print(h1)

k=re.split(r"[ ,;]".s)
print(k)

