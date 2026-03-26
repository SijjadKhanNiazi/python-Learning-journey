from .data import load_dataset, preprocess, DATA_VERSION

# CORRECTION: Use relative import for the model module
from . import model as ml_model

# CORRECTION: Corrected variable name 'data_received'
data_received = load_dataset("training_data_source")

# Process data (using corrected variable name)
processed_data = preprocess(data_received)

# CORRECTION: Instantiate the Predictor class from the ml_model module
my_predictor = ml_model.Predictor(5) # '5' as a placeholder for feature_count

# CORRECTION: Corrected variable name 'predicted_data'
predicted_data = my_predictor.make_prediction(processed_data[0])

# CORRECTION: Corrected variable name in print statement
print(f"Predicted data is: {predicted_data}")

# ADDED: Print DATA_VERSION as per the task requirement
print(f"Data Version: {DATA_VERSION}")