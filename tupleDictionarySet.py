student_ids = [101,105,103,101,106,103]
unique_ids = set(student_ids)
unique_ids.add(107)
print(unique_ids)
print(105 in unique_ids)

product_info  = {
    "name" : "laptop",
    "price" : 1200,
    "in stock" : True

}

print("--------dictionary data------\n\n")
print(f"product info given below :\n {product_info}")
print(f"price in product info is {product_info.get("price")}")
product_info.update( {"brand" : "TechCo"})
print(product_info)
print(product_info.get("warranty"))
