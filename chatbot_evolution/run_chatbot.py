#!/usr/bin/env python3
"""
AI Chatbot Launcher - Educational Version System
Run different versions of the chatbot to see AI evolution
"""

import sys
import os

def show_menu():
    print("\n" + "="*50)
    print("AI CHATBOT EVOLUTION - Educational Demo")
    print("="*50)
    print("0. This means quit.")
    print("1. Version 1 - Basic Chatbot (if/else only)")
    print("2. Version 2 - Emotional Chatbot (+ emotion detection)")
    print("3. Version 3 - Smart Chatbot (+ fuzzy matching)")
    print("4. Version 4 - Conversation memory")
    print("5. Version 5 - Advanced AI (persistent memory + analytics)")
    print("6. Exit")
    print("="*50)

def run_version(version):
    print(f"\n🤖 Starting Version {version} Chatbot...")
    print(f"📚 Features: {get_features(version)}")
    print("-" * 40)
    
    try:
        if version == 1:
            from v1_chatbot import SimpleChatbot
            chatbot = SimpleChatbot()
        elif version == 2:
            from v2_chatbot import EmotionalChatbot
            chatbot = EmotionalChatbot()
        elif version == 3:
            from v3_chatbot import SmartChatbot
            chatbot = SmartChatbot()
        elif version == 4:
            from v4_chatbot import AIChatbot
            chatbot = AIChatbot()
        elif version == 5:
            from v5_chatbot import AdvancedAIChatbot
            chatbot = AdvancedAIChatbot()
        
        # Run the chatbot loop
        print(f"{get_chatbot_name(version)}: Hello! Type 'quit' to exit.")
        
        while True:
            user_input = input("You: ").lower()
            
            if user_input == 'quit':
                print(f"{get_chatbot_name(version)}: Goodbye!")
                break
            
            response = chatbot.get_response(user_input)
            print(f"{get_chatbot_name(version)}:", response)
            
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error: {e}")

def get_chatbot_name(version):
    names = {
        1: "Simple Chatbot",
        2: "Emotional Chatbot", 
        3: "Smart Chatbot",
        4: "AI Chatbot",
        5: "Advanced AI Chatbot"
    }
    return names.get(version, "Chatbot")

def get_features(version):
    features = {
        1: "Basic responses, Learning capability",
        2: "Basic responses, Learning, Emotion detection",
        3: "Basic responses, Learning, Emotions, Fuzzy matching",
        4: "Basic responses, Learning, Emotions, Fuzzy matching, Conversation memory",
        5: "Basic responses, Learning, Emotions, Fuzzy matching, Persistent memory + Analytics"
    }
    return features.get(version, "Unknown")

def main():
    print("🎓 Welcome to AI Chatbot Evolution!")
    print("See how AI evolves from simple rules to intelligent responses.")
    
    while True:
        show_menu()
        
        try:
            choice = input("\nSelect version (1-6): ").strip()
            
            if choice == '6':
                print("\n🎓 Thanks for learning AI evolution!")
                break
            elif choice == '0':
                print("\n🎓 Thanks for learning AI evolution!")
                break
            elif choice in ['1', '2', '3', '4', '5']:
                run_version(int(choice))
                # After returning from version, ask if they want to continue
                continue_choice = input("\nContinue with another version? (y/n): ").strip().lower()
                if continue_choice not in ['y', 'yes']:
                    print("\n🎓 Thanks for learning AI evolution!")
                    break
            else:
                print("❌ Please enter 0-6")
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except ValueError:
            print("❌ Please enter a valid number")

if __name__ == "__main__":
    main()
