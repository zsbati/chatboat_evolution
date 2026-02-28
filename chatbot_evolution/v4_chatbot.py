from v3_chatbot import SmartChatbot
import json
from datetime import datetime

class AIChatbot(SmartChatbot):
    def __init__(self):
        super().__init__()
        self.conversation_history = []
        self.max_history = 10  # Remember last 10 exchanges
        
    def add_to_history(self, user_input, bot_response):
        """Add conversation to memory"""
        self.conversation_history.append({
            'timestamp': datetime.now().strftime('%H:%M:%S'),
            'user': user_input,
            'bot': bot_response
        })
        
        # Keep only last max_history entries
        if len(self.conversation_history) > self.max_history:
            self.conversation_history.pop(0)
    
    def get_contextual_response(self, user_input):
        """Generate response considering conversation context"""
        user_input_lower = user_input.lower()
        
        # Check for references to previous conversation
        if any(word in user_input_lower for word in ['what did you say', 'repeat', 'again', 'back to', 'what was that']):
            if self.conversation_history:
                last_exchange = self.conversation_history[-1]
                return f"I said: '{last_exchange['bot']}' (from {last_exchange['timestamp']})"
        
        # Check for follow-up questions
        if any(word in user_input_lower for word in ['and', 'also', 'what about', 'tell me more', 'what else']):
            if len(self.conversation_history) >= 2:
                prev_exchange = self.conversation_history[-2]
                return f"Following up on our discussion about '{prev_exchange['user']}', let me help with that."
        
        # Check for clarification requests
        if any(word in user_input_lower for word in ['what do you mean', 'explain', 'clarify', 'what are you talking about']):
            if self.conversation_history:
                last_exchange = self.conversation_history[-1]
                return f"I was responding to when you said '{last_exchange['user']}'"
        
        # Check for topic continuation
        if any(word in user_input_lower for word in ['continue', 'go on', 'more about that']):
            if len(self.conversation_history) >= 3:
                topic_exchange = self.conversation_history[-3]
                return f"Continuing our topic about '{topic_exchange['user']}'..."
        
        # Use parent's response logic for normal cases
        return super().get_response(user_input)
    
    def get_response(self, user_input):
        """Override to add conversation memory"""
        # Get response using contextual logic
        response = self.get_contextual_response(user_input)
        
        # Add to conversation history
        self.add_to_history(user_input, response)
        
        return response
    
    def show_history(self):
        """Display conversation history"""
        if not self.conversation_history:
            return "No conversation history yet."
        
        history_text = "Recent conversation:\n"
        for i, exchange in enumerate(self.conversation_history[-5:], 1):  # Show last 5
            history_text += f"{i}. [{exchange['timestamp']}] You: {exchange['user']}\n"
            history_text += f"   Bot: {exchange['bot']}\n"
        
        return history_text

def main():
    chatbot = AIChatbot()
    print("AI Chatbot: Hello! Type 'quit' to exit, 'history' to see conversation memory.")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == 'quit':
            print("AI Chatbot: Goodbye!")
            break
        elif user_input == 'history':
            print(chatbot.show_history())
            continue
        
        response = chatbot.get_response(user_input)
        print("AI Chatbot:", response)

if __name__ == "__main__":
    main()
