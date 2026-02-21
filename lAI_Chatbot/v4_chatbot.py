from v3_chatbot import SmartChatbot

class AIChatbot(SmartChatbot):
    # This is the complete AI - inherits all features from previous versions
    # No new methods needed - this represents the complete AI system
    
    pass

def main():
    chatbot = AIChatbot()
    print("AI Chatbot: Hello! Type 'quit' to exit.")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == 'quit':
            print("AI Chatbot: Goodbye!")
            break
        
        response = chatbot.get_response(user_input)
        print("AI Chatbot:", response)

if __name__ == "__main__":
    main()
