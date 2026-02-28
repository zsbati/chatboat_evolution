from v4_chatbot import AIChatbot
import json
import os
from datetime import datetime
from collections import Counter

class AdvancedAIChatbot(AIChatbot):
    def __init__(self):
        super().__init__()
        self.conversation_file = "conversation_history.json"
        self.response_scores = {}  # Track response effectiveness
        self.topics = []  # Track conversation topics
        self.max_persistent_history = 50  # Save more to file
        
    def load_persistent_history(self):
        """Load conversation history from file"""
        try:
            with open(self.conversation_file, 'r') as f:
                data = json.load(f)
                self.conversation_history = data.get('history', [])
                self.response_scores = data.get('scores', {})
                self.topics = data.get('topics', [])
        except FileNotFoundError:
            self.conversation_history = []
            self.response_scores = {}
            self.topics = []
    
    def save_persistent_history(self):
        """Save conversation history to file"""
        data = {
            'history': self.conversation_history[-self.max_persistent_history:],
            'scores': self.response_scores,
            'topics': self.topics[-20:]  # Keep last 20 topics
        }
        with open(self.conversation_file, 'w') as f:
            json.dump(data, f, indent=2)
    
    def extract_topics(self, user_input):
        """Extract topics from conversation"""
        # Simple topic extraction based on keywords
        topic_keywords = {
            'name': ['name', 'call', 'who are you'],
            'age': ['old', 'age', 'birthday'],
            'emotion': ['sad', 'happy', 'tired', 'angry'],
            'identity': ['what are you', 'what do you do'],
            'farewell': ['bye', 'goodbye', 'quit', 'exit']
        }
        
        user_input_lower = user_input.lower()
        for topic, keywords in topic_keywords.items():
            if any(keyword in user_input_lower for keyword in keywords):
                return topic
        
        return 'general'
    
    def rank_responses(self, user_input, possible_responses):
        """Rank responses by effectiveness score"""
        if not possible_responses:
            return None
            
        # If we have scores, use them
        if user_input in self.response_scores:
            scored_responses = []
            for response in possible_responses:
                score = self.response_scores.get(response, 0)
                scored_responses.append((response, score))
            
            # Sort by score (highest first)
            scored_responses.sort(key=lambda x: x[1], reverse=True)
            return scored_responses[0][0]
        
        # Otherwise, return random choice
        import random
        return random.choice(possible_responses)
    
    def get_advanced_contextual_response(self, user_input):
        """Enhanced contextual response with topic tracking"""
        user_input_lower = user_input.lower()
        
        # Extract and track topic
        topic = self.extract_topics(user_input)
        if topic != 'general':
            self.topics.append({
                'topic': topic,
                'timestamp': datetime.now().strftime('%H:%M:%S'),
                'user_input': user_input
            })
        
        # Enhanced reference detection
        if any(word in user_input_lower for word in ['what did you say', 'repeat', 'again', 'back to', 'what was that', 'tell me again']):
            if self.conversation_history:
                last_exchange = self.conversation_history[-1]
                return f"I said: '{last_exchange['bot']}' (from {last_exchange['timestamp']})"
        
        # Enhanced follow-up detection
        if any(word in user_input_lower for word in ['and', 'also', 'what about', 'tell me more', 'what else', 'continue']):
            if len(self.conversation_history) >= 2:
                prev_exchange = self.conversation_history[-2]
                return f"Following up on our discussion about '{prev_exchange['user']}', let me help with that."
        
        # Enhanced clarification detection
        if any(word in user_input_lower for word in ['what do you mean', 'explain', 'clarify', 'what are you talking about', 'what do you mean']):
            if self.conversation_history:
                last_exchange = self.conversation_history[-1]
                return f"I was responding to when you said '{last_exchange['user']}'"
        
        # Topic continuation
        if any(word in user_input_lower for word in ['continue', 'go on', 'more about that', 'keep talking']):
            if len(self.conversation_history) >= 3:
                topic_exchange = self.conversation_history[-3]
                return f"Continuing our topic about '{topic_exchange['user']}'..."
        
        # Use parent's response logic for normal cases
        return super().get_contextual_response(user_input)
    
    def get_response(self, user_input):
        """Enhanced response with ranking and persistence"""
        # Load persistent history
        if not hasattr(self, '_history_loaded'):
            self.load_persistent_history()
            self._history_loaded = True
        
        # Get response using enhanced contextual logic
        response = self.get_advanced_contextual_response(user_input)
        
        # If we have multiple responses for this input, rank them
        if user_input in self.knowledge and len(self.knowledge[user_input]) > 1:
            response = self.rank_responses(user_input, self.knowledge[user_input])
        
        # Add to conversation history
        self.add_to_history(user_input, response)
        
        # Save persistent history periodically
        if len(self.conversation_history) % 5 == 0:  # Save every 5 exchanges
            self.save_persistent_history()
        
        return response
    
    def show_analytics(self):
        """Show conversation analytics"""
        if not self.conversation_history:
            return "No conversation data yet."
        
        # Topic analysis
        topic_counter = Counter([t['topic'] for t in self.topics])
        most_common_topics = topic_counter.most_common(3)
        
        analytics = f"📊 Conversation Analytics:\n"
        analytics += f"Total exchanges: {len(self.conversation_history)}\n"
        analytics += f"Topics discussed: {len(topic_counter)}\n"
        analytics += f"Top topics: {', '.join([f'{topic}({count})' for topic, count in most_common_topics])}\n"
        
        if self.response_scores:
            best_response = max(self.response_scores.items(), key=lambda x: x[1])
            analytics += f"Most effective response: '{best_response[0]}' (score: {best_response[1]})"
        
        return analytics
    
    def rate_response(self, rating):
        """Allow user to rate response quality"""
        if self.conversation_history:
            last_response = self.conversation_history[-1]['bot']
            current_score = self.response_scores.get(last_response, 0)
            
            # Update score (simple: +1 for good, -1 for bad)
            if rating.lower() in ['good', 'great', 'helpful']:
                self.response_scores[last_response] = current_score + 1
            elif rating.lower() in ['bad', 'poor', 'unhelpful']:
                self.response_scores[last_response] = current_score - 1
            
            self.save_persistent_history()
            return f"Thanks for the feedback! Response score updated."

def main():
    chatbot = AdvancedAIChatbot()
    print("Advanced AI Chatbot: Hello! Type 'quit' to exit, 'history' for conversation memory, 'analytics' for insights, or 'rate good/bad' to rate responses.")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input == 'quit':
            chatbot.save_persistent_history()  # Final save
            print("Advanced AI Chatbot: Goodbye!")
            break
        elif user_input == 'history':
            print(chatbot.show_history())
            continue
        elif user_input == 'analytics':
            print(chatbot.show_analytics())
            continue
        elif user_input.startswith('rate '):
            rating = user_input[5:]  # Get rating after 'rate '
            print(chatbot.rate_response(rating))
            continue
        
        response = chatbot.get_response(user_input)
        print("Advanced AI Chatbot:", response)

if __name__ == "__main__":
    main()
