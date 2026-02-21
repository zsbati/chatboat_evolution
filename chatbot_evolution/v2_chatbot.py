from v1_chatbot import SimpleChatbot

class EmotionalChatbot(SimpleChatbot):
    def detect_emotion(self, user_input):
        # Simple emotion detection based on keywords
        user_input = user_input.lower()
        if any(word in user_input for word in ['sad', 'unhappy', 'depressed', 'angry', 'mad']):
            return 'sad'
        elif any(word in user_input for word in ['happy', 'great', 'awesome', 'excited', 'love']):
            return 'happy'
        elif any(word in user_input for word in ['tired', 'exhausted', 'sleepy']):
            return 'tired'
        return 'neutral'

    def get_response(self, user_input):
        # Convert input to lowercase for consistency
        user_input = user_input.lower()
        
        # Detect emotion for more personalized responses
        emotion = self.detect_emotion(user_input)

        # If we have a response for this input, return it
        if user_input in self.knowledge:
            import random
            response = random.choice(self.knowledge[user_input])
            
            # Add emotional touch to response
            if emotion == 'sad':
                return f"{response} I hope you feel better soon."
            elif emotion == 'happy':
                return f"{response} That's great to hear!"
            elif emotion == 'tired':
                return f"{response} Make sure to get some rest!"
            else:
                return response
        else:
            # If we don't know how to respond, ask for help
            new_response = input("I don't know how to respond to that. How should I respond? ")

            # Store the new response
            if user_input not in self.knowledge:
                self.knowledge[user_input] = []
            self.knowledge[user_input].append(new_response)
            self.save_knowledge()

            return "Thanks for teaching me! I'll remember that."

def main():
    chatbot = EmotionalChatbot()
    print("Emotional Chatbot: Hello! Type 'quit' to exit.")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == 'quit':
            print("Emotional Chatbot: Goodbye!")
            break
        
        response = chatbot.get_response(user_input)
        print("Emotional Chatbot:", response)

if __name__ == "__main__":
    main()
