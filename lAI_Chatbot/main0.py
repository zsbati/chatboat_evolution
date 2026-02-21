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
        
        # Clean punctuation from user input
        import string
        user_clean = user_input.translate(str.maketrans('', '', string.punctuation))
        
        best_match = None
        best_score = 0
        
        for pattern in stored_patterns:
            pattern_lower = pattern.lower()
            pattern_clean = pattern_lower.translate(str.maketrans('', '', string.punctuation))
            
            # Calculate similarity score
            score = 0
            
            # Exact match gets highest score
            if user_clean == pattern_clean:
                score = 100
            # Check for exact word matches (better than contains)
            elif user_clean.split() == pattern_clean.split():
                score = 95
            # Check for high word overlap (most important)
            else:
                user_words = set(user_clean.split())
                pattern_words = set(pattern_clean.split())
                common_words = user_words & pattern_words
                word_overlap = len(common_words) / max(len(user_words), len(pattern_words))
                
                # Prioritize patterns with more word overlap
                if word_overlap >= 0.7:  # 70%+ word overlap
                    score = 85
                elif word_overlap >= 0.5:  # 50%+ word overlap
                    score = 70
                # Pattern contains user input or vice versa (lower priority)
                elif pattern_clean in user_clean or user_clean in pattern_clean:
                    score = 60
                # Check for common words (lowest priority)
                elif any(word in pattern_clean for word in user_clean.split()) or any(word in user_clean for word in pattern_clean.split()):
                    score = 40
                # Check for partial character match (very low priority)
                else:
                    common_chars = set(user_clean) & set(pattern_clean)
                    score = (len(common_chars) / max(len(user_clean), len(pattern_clean))) * 20
            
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
                # Show both the response AND what we thought they meant
                return f"{response}\n\n(I understood that as: '{best_match}')"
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
