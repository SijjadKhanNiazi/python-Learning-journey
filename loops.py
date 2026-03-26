numbers = [1,2,3,4,5,6,7,8,9,10]
for num in numbers:
    print(num)
    if num%2==0:
        print(f"{num} is even number \n")

var = 10
while var>0:
    print(f"energy level is {var}")
    if var == 4:
        print(f"energy level is {var}")
        print("\n...recharging!")
        var-=1
        continue
    var -=2
