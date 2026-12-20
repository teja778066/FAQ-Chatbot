 print("Welcome to FAQ Chatbot!")

faqs = {
    "hello": "Hello! How can I help you?",
    "what is python": "Python is a programming language.",
    "what is ai": "AI means Artificial Intelligence.",
    "what is chatbot": "A chatbot is a program that answers questions.",
    "thank you": "you're welcome!",
"what is java" : "Java is a programming language.",
"what is computer": "A computer is an electronic device.",
"what is internet": "The internet connects computers worldwide.",
"what is python used for": "Python is used for AI, web development and data science.",
"who created python": "Python was created by Guido van Rossum.","what is java": "Java is a programming language.",
"what is computer": "A computer is an electronic device.",
"what is internet": "The internet connects computers worldwide.",
"what is python used for": "Python is used for AI, web development and data science.",
"who created python": "Python was created by Guido van Rossum.",
}
while True:
    question = input("\nAsk your question (or type exit): ").lower()

    if question == "exit":
        print("Thank you for using FAQ Chatbot!")
        break

    elif question in faqs:
        print("Bot:", faqs[question])

    else:
        print("Bot: Sorry, I don't know the answer.")
