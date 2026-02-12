class comparision:
    def __init__(self,num1,num2):
        self.num1=num1
        self.num2=num2
    def greaterthan(self):
        if(self.num1>self.num2):
            print(f"{self.num1}-is greater")
        else:
            print(f"{self.num2}-is greater")
print(add(2,3))
print(sub(2,3))
print(mul(2,3))
print(floordiv(2,3))

