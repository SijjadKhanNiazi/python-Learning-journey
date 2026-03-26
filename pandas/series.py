'''import pandas as pd
data = pd.Series([1,2,3,4,5,6,7],index= ['a','b','c','d','e','f','g'])
print(data) 
print(f"data at indexx c is : {data['c']}")
'''
'''import pandas
data = {
    'name' : ["sijjad", "usman","alyasa"],
    id : [33,23,49],
    'cgpa' : [3.7,3.69,3.4]
}

df = pandas.DataFrame(data)
print(df)'''

import pandas as pd

datarows = [
    {
        'name':"sijjad",'id':33,'uni':"UMW"
    },
    {
        'name':"usman",'id':23,'uni':"UMW"
    }
]

df = pd.DataFrame(datarows)
print(df)
