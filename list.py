my_course = ["python","AI","linear algebra","data science"]
print(my_course)
print(my_course[1])
print(my_course[-1])
my_course[2]= "mashine learning"
print(f"updated courses are : {my_course}")
my_course.append("deep learning")
print(f"another element in the list now list is : {my_course}")
my_course.remove("AI")
print(f"AI is removed... list : {my_course}")
print(f"length of the list is : {len(my_course)}")