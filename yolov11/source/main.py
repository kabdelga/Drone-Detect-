import copy 

class MYHACKER : 
    name="khaled"
    _instance=None
    
    def __new__(cls):
        print("inside the __new__ ")
        # print(_instance)/
        if cls._instance is None : 
            cls._instance=super().__new__(cls)
        return cls._instance
        
    def __init__(self):
        print("inside the constructor ")
        pass

    def ss(self):
        print("inside SS ")

        pass

















def mywrap(func):
    def ns():
        ret=func()
        print("sddddddddddddddddddd")
        print("firs return",ret)

        print("sddddddddddddddddddd")
        return ret
    return ns



def Copy():
    original =[["dsasd",2,400],["swwww"]]
    c={"sad":12,"happy":"khaled"}
    s=original
    print(type(original))
    print(type(c))
    print(c["sad"])
    c["sad"]="khaled"
    for i in c[0]:
        print(i)
    print(c["sad"])
    shallow=copy.copy(original)
    deep=copy.deepcopy(original)
    original[0][0]=24
    print(shallow)
    print(deep)
    print(s)


# @mywrap
def reverssinput(rv:str):
    return str(rv[::-1])

def issmae(entr1,entr2):
    entr1,entr2=entr1.strip('\r'),entr2.strip('\r')
    if entr1 == entr2 :
        print("same ")
    else: 
        print("not ")
        print(f"entry 1",len(entr1))
        print(f"entry 2",len(entr2))

    pass
@mywrap
def pp():
    print("pp")
def main():
    myin:str=str(input("enter the name \n"))
    print(reverssinput(myin))
    pp()
    # entr1=str(input("pls enter first \n"))
    # entr2=str(input("pls enter sec\n"))
    # issmae(entr1,entr2)
    # khal=MYHACKER()
    # khal2=MYHACKER()
    # print(MYHACKER)
    # print(khal)
    # print(khal2)
    # print(khal is khal2)
    # print(khal2.name)
    # khal2.name="NWWW"
    # print(khal.name)
    # khal.ss()

    pass

main()