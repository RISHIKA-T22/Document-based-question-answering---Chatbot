def load_document(file_path):
    with open(file_path, 'r') as file:
        return file.readlines()

def find_answer(question, document_lines):
    question = question.lower()
    best_match = []

    for line in document_lines:
        line_lower = line.lower()
        if any(word in line_lower for word in question.split()):
            best_match.append(line.strip())

    return best_match


def chatbot():
    print("📄 Document Chatbot (type 'exit' to quit)\n")
    
    document = load_document("data.txt")

    while True:
        question = input("Ask a question: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        answers = find_answer(question, document)

        if answers:
            print("\nAnswer:")
            for ans in answers:
                print("-", ans)
        else:
            print("No relevant information found.\n")


if __name__ == "__main__":
    chatbot()