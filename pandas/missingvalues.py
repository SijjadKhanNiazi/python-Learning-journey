import pandas as pd
import numpy as np

data_with_nan = {
    'a' : [1,2,np.nan,4],
    'b' : [5,np.nan,7,8],
    'c' : [9,10,11,12]
}

nan_data = pd.DataFrame(data_with_nan)
#print(nan_data)

#print(f"printing missing vlaues : \n{nan_data.isnull()}")

cleanedData = nan_data.dropna() #drop rows with missing values
#drop rows with missing values  print(cleanedData)


filed_data = nan_data.fillna(0)
print(filed_data)