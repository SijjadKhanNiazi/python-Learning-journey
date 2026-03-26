import pandas as pd

sales = pd.read_csv("sales_data.csv")
# print(sales.iloc[:,:3]) or print(sales.head(3))

#print(sales.columns.tolist()) or print(sales.columns)
#print(sales.shape)

#print(sales[['OrderId','ProductId']])

'''filterData = sales[sales.Region.apply(lambda x: x == 'east')]
print(filterData)'''

'''filterData = sales[sales.Quantity.apply(lambda x: x>3)]
print(filterData)'''

'''sales['Total_price'] = sales.Price * sales.Quantity

print(sales)

sales.to_csv('sales_daata.csv',index=False)'''