def safe_divide():
    while True:
        try:
            divident=float(input("enter a divident"))
            divisor=float(input("enter a divisor"))
            result = divident/divisor
            return result
            continue
        except ZeroDivisionError: 
            print("zero divisor error occoured! ")
        except ValueError:
            print("value error occoured try a valid nummber")
        
        break
    

result = safe_divide()

print(f"your result is : {result}")
        
