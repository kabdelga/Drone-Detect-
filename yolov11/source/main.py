import copy 

def mywrap(func):
    def wrapper(*arg, **kwargs):
        ret=func(*arg, **kwargs)
        print("sddddddddddddddddddd")
        print("firs return",ret)

        print("sddddddddddddddddddd")
        return ret
    return wrapper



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


@mywrap
def reverssinput(rv:str):
    return str(rv[::-1])




def main():
    myin:str=str(input("enter the name \n"))
    print(reverssinput(myin))
    pass

main()