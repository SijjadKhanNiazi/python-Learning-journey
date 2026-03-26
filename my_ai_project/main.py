from my_ai_project.data import load_dataset , preprocess , DATA_VERSION
import my_ai_project.model as m1_model
data_recived = load_dataset("training_data")
processed_data = preprocess(data_recived)
my_predictor = m1_model(5)
prdict_data= my_predictor.make_prediction(processed_data[0])
print(f"prdicted data is : {prdict_data}")
print(DATA_VERSION)
