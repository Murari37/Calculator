'''class len1:
    def _init_(self,data):
        self.data=data
    def _len_(self):
        return len(self.data)
a=[1,2,3,4]
o=len1(a)
print(len(o))

class get1:
    def _init_(self,data):
        self.data=data
    def _getitem_(self,index):
        return self.data[index]
a=[1,2,3,4]
o=get1(a)
print(o[3])

class set1:
    def _init_(self,data):
        self.data=data
    def _setitem_(self,index,value):
        self.data[index]=value

li=[3,10,52,63]
p=set1(li)
p[2]=50
print(p.data)

class contain1:
    def _init_(self,data):
        self.data=data



    def _contains_(self,item):
        return item in self.data
a=[1,2,3,4]
v=contain1(a)
print(1 in v)
print(20 in v)'''

class set1:
    def _init_(self,data):
        self.data=data
    def _delitem_(self,index,value):