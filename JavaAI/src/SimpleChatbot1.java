import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class SimpleChatbot1 {

    private Map<String, String> responses;

    public SimpleChatbot1() {
        responses = new HashMap<>();
        initializeResponses();
    }

    private void initializeResponses() {
        responses.put("hello", "Hello! How can I assist you today?");
        responses.put("how are you", "I'm just a chatbot, but I'm here to help!");
        responses.put("bye", "Goodbye! Have a great day!");
        // Add more responses as needed
    }

    public void chat() {
        Scanner scanner = new Scanner(System.in);
        System.out.println("Chatbot: Enter a command (type 'exit' to quit):");

        while (true) {
            String input = scanner.nextLine();
            if (input.equalsIgnoreCase("exit")) {
                break;
            }

            String response = getResponse(input);
            System.out.println("Chatbot: " + response);
        }

        scanner.close();
    }

    private String getResponse(String input) {
        return responses.getOrDefault(input.toLowerCase(), "Unknown command. Please try again.");
    }

    public static void main(String[] args) {
        SimpleChatbot1 chatbot = new SimpleChatbot1();
        chatbot.chat();
    }
}