
MODEL_NAME = "SimpleLinearModel"

class Predictor:
    def __init__(self, feature_count):
        self.feature_count = feature_count
        print(f"Predictor initialized with {feature_count} features.")

    def make_prediction(self, input_value):
        # Simple linear prediction (just for example)
        return input_value * 2 + 5