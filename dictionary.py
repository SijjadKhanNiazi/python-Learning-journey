ai_model_config = {
    "model_name" : "neural network",
    "version" : 1.0,
    "learning rate" : 0.01,
    "num layers" : 5
}

print(ai_model_config,"\n\n")
print(ai_model_config["learning rate"])
ai_model_config["learning rate"] = 0.005
ai_model_config["activation_function"] = "ReLu"
print(f"\n new dictionary is = {ai_model_config}")
del ai_model_config["version"]
print(f"\n\n updated dictionary is  = {ai_model_config}")

print(f"\n\nafter deleting version key updated dictionary keys are = \n {ai_model_config.keys()}")
print(f"\n\n final dictionay all values are = {ai_model_config.values()}")


