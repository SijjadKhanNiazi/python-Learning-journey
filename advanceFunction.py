'''def myfun(*message):
    for msg  in message:
        print(msg)
        
myfun("hello","sijjad")

def profile(**prof):
    for key,value in prof.items():
        print(f"{key} : {value}")
profile(name = "sijjad", classname = "bs", age = 21)'''

'''prices = [10,50,25,75,5.00,12,25]
newprice = list(map( lambda x:((10/100)*x)+x,prices))
print(newprice)'''

temp = [22,19,30,15,25,35,20]
highertem = list(filter(lambda x:x>=25,temp))
print(highertem)

