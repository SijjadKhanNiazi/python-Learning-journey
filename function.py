def calculate_similarity_score(feature1_val,feature2_val,weight=1.0):
    score = ((feature1_val + feature2_val)/2)*weight 
    return score

score = calculate_similarity_score(33,67)
print(f"your first score is : {score}")
score = calculate_similarity_score(33,67,3)
print(f"\nyour new score is : {score}")

