with open("ai_goals.txt","w") as file:
    file.write("My first goal is to learn Python.\n")
    file.write("My second goal is to understand Machine Learning.\n")
    file.write("My third goal is to build an AI project.\n")
with open("ai_goals.txt","r") as file:
    for line in file:
        print(line.strip())