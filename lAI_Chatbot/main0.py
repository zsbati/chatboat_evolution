import json
import random
import os


class SimpleChatbot:
    def __init__(self):
        self.knowledge = {}
        self.load_knowledge()

    def load_knowledge(self):
        # Try to load existing knowledge from file
        try:
            with open('chatbot_knowledge.json', 'r') as f:
                self.knowledge = json.load(f)
        except FileNotFoundError:
            self.knowledge = {}

    def save_knowledge(self):
        # Save knowledge to file
        with open('chatbot_knowledge.json', 'w') as f:
            json.dump(self.knowledge, f)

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

    def fuzzy_match(self, user_input, stored_patterns):
        # Try to find the best match using fuzzy matching
        user_input = user_input.lower()
        best_match = None
        best_score = 0
        
        for pattern in stored_patterns:
            pattern_lower = pattern.lower()
            
            # Calculate similarity score
            score = 0
            
            # Exact match gets highest score
            if user_input == pattern_lower:
                score = 100
            # Pattern contains user input or vice versa
            elif pattern_lower in user_input or user_input in pattern_lower:
                score = 80
            # Check for common words
            elif any(word in pattern_lower for word in user_input.split()) or any(word in user_input for word in pattern_lower.split()):
                score = 60
            # Check for partial character match
            else:
                common_chars = set(user_input) & set(pattern_lower)
                score = (len(common_chars) / max(len(user_input), len(pattern_lower))) * 40
            
            if score > best_score and score >= 50:  # Minimum threshold
                best_score = score
                best_match = pattern
                
        return best_match, best_score

    def get_response(self, user_input):
        # Convert input to lowercase for consistency
        user_input = user_input.lower()
        
        # Detect emotion for more personalized responses
        emotion = self.detect_emotion(user_input)

        # First try exact match
        if user_input in self.knowledge:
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
        
        # Try fuzzy matching if no exact match
        patterns = list(self.knowledge.keys())
        best_match, score = self.fuzzy_match(user_input, patterns)
        
        if best_match and score >= 50:  # If we found a good match
            response = random.choice(self.knowledge[best_match])
            
            # Add emotional touch to fuzzy match too
            if emotion == 'sad':
                return f"{response} I hope you feel better soon."
            elif emotion == 'happy':
                return f"{response} That's great to hear!"
            elif emotion == 'tired':
                return f"{response} Make sure to get some rest!"
            else:
                return f"{response} (I think you meant '{best_match}')"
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
    print("Simple Chatbot: Hello! Type 'quit' to exit.")
    chatbot = SimpleChatbot()

    while True:
        user_input = input("You: ").lower()

        if user_input == 'quit':
            print("Simple Chatbot: Goodbye!")
            break

        response = chatbot.get_response(user_input)
        print("Simple Chatbot:", response)


if __name__ == "__main__":
    main()
