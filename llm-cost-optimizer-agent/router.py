def select_model(complexity):

    if complexity == "simple":
        return "Meta-Llama-3.1-8B-Instruct"

    elif complexity == "medium":
        return "Meta-Llama-3.3-70B-Instruct"

    else:
        return "DeepSeek-R1-Distill-Llama-70B"