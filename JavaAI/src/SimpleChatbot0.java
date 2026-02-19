import java.util.Scanner;

public class SimpleChatbot0 {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        String userInput;

        System.out.println("Chatbot: Hi! I'm a simple chatbot. Type 'exit' to end the chat.");

        while (true) {
            System.out.print("You: ");
            userInput = scanner.nextLine().toLowerCase(); // Convert input to lowercase for easy comparison

            if (userInput.equals("exit") || userInput.equals("quit")) {
                System.out.println("Chatbot: Goodbye! Have a great day!");
                break;
            } else if (userInput.contains("hello") || userInput.contains("hi")) {
                System.out.println("Chatbot: Hello! How can I help you?");
            } else if (userInput.contains("how are you")) {
                System.out.println("Chatbot: I'm just a program, but I'm doing fine! How about you?");
            } else if (userInput.contains("name")) {
                System.out.println("Chatbot: I am just a simple chatbot without a fancy name!");
            } else {
                System.out.println("Chatbot: I'm not sure how to respond to that.");
            }
        }

        scanner.close();
    }
}