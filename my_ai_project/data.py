DATA_VERSION = "2.0"

def load_dataset(name):
    print(f"Loading dataset: {name}")
    return [10, 20, 30, 40, 50] # Placeholder data

def preprocess(data_list):
    print("Preprocessing data...")
    return [x / 10 for x in data_list]