def calculate_safe_avg(data_list):
    total_sum=0
    count=0
    for item in data_list:
        try:
            number = float(item)
            if number <= 0 :
                print(f"skippin non positive number {number}")
                continue
            elif number > 0:
                total_sum += number
                count+=1
        except ValueError:
            print(f"Skipping invalid data type: '{number}' (not a number")
        except Exception as e:
            print("An unexpected error occurred while processing '{number}': {e}")

    if count ==0:
        print("No valid positive numbers found to calculate average")
        return None
    elif count>0:
        average = total_sum/count
        return average


list1 = [10,20,30,40,50]
list2 = [1,2,'three',4,5.5]
list3 = [5,-2,10,0,8]
list4 = []
list5 = ['a', 'b', 'c', 'd']
list6 = [100, -1, 'xyz', 200]
            

avg = calculate_safe_avg(list6)
print(f"avg is {avg}")



