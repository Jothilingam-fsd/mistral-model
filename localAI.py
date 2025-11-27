import ollama

while True: 
    question = input("Ask something (or type 'exit' to quiet):")

    if question.lower() in ['exit', 'quiet']:
        print("Goodbye!")
        break

    response = ollama.generate(model='mistral', prompt=question)

    print("Answer:", response['response'])