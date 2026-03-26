def calculator(operation, num1,num2):
    num3=None
    try:
        if operation == "add" :
            num3 = num1 + num2
        elif operation == "subtract":
            num3 = num1-num2
        elif operation == "multiply":
            num3 = num1*num2
        elif operation == "divide":
            if num2 == 0:
                raise ZeroDivisionError(f"Error! '{num2}' should't be 0")
            else:
                num3 = num1/num2
        else:
            raise ValueError(f"Error! Invalid operation: '{operation}'. Please use 'add', 'subtract', 'multiply', or 'divide'.")

    except ValueError:
        print("Error! {num1} or {num2} should be the integers")
        return None
    except TypeError:
        print("Error! use integers please.")
        return None
    except Exception as e:
        print(f"Error! unexpected error found as {e}")
        return None
    else:
        print(f"Successfully calculated : {num1} {operation} {num2}")
        return num3
    finally:
        print(f"calculation finished! \n\n your result is : '{num3}'.")

print("--- Test Cases ---")
print(f"1. 5 + 3 = {calculator('add', 5, 3)}")
print(f"2. 10 - 4 = {calculator('subtract', 10, 4)}")
print(f"3. 6 * 2 = {calculator('multiply', 6, 2)}")
print(f"4. 15 / 3 = {calculator('divide', 15, 3)}")
print(f"5. 10 / 0 = {calculator('divide', 10, 0)}") # ZeroDivisionError
print(f"6. 'abc' + 5 = {calculator('add', 'abc', 5)}") # TypeError
print(f"7. 8 ^ 2 = {calculator('power', 8, 2)}") # ValueError
print(f"8. [] * 3 = {calculator('multiply', [], 3)}") # General unexpected error (TypeError)