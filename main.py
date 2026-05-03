import time
import re
from textblob import TextBlob
from colorama import Fore, Style, init

init(autoreset=True)

history = []
counts = {"positive": 0, "neutral": 0, "negative": 0}

def show_processing_animation():
    animation = ["🕵️ Analyzing.", "🕵️ Analyzing..", "🕵️ Analyzing..."]
    for i in range(3):
        print(animation[i % len(animation)], end="\r")
        time.sleep(0.5)
    print(" " * 30, end="\r")

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        sentiment = "positive"
        color = Fore.GREEN
    elif polarity < 0:
        sentiment = "negative"
        color = Fore.RED
    else:
        sentiment = "neutral"
        color = Fore.YELLOW

    counts[sentiment] += 1
    history.append((text, sentiment, polarity))

    print(color + f"Sentiment: {sentiment.upper()} (Polarity: {polarity:.2f})" + Style.RESET_ALL)

def execute_command(command):
    if command == "summary":
        print("\nSummary:")
        for k, v in counts.items():
            print(f"{k.capitalize()}: {v}")
    elif command == "reset":
        history.clear()
        for k in counts:
            counts[k] = 0
        print("Data reset.")
    elif command == "history":
        if not history:
            print("No history available.")
        else:
            for i, (text, sentiment, polarity) in enumerate(history, 1):
                print(f"{i}. {text} -> {sentiment} ({polarity:.2f})")
    elif command == "help":
        print("Commands: summary, reset, history, help, exit")
    else:
        print("Unknown command. Type 'help'.")

def get_valid_name():
    while True:
        name = input("Enter your name: ").strip()
        if re.fullmatch(r"[A-Za-z]+", name):
            return name
        print("Invalid name. Use alphabetic characters only.")

def save_report(username):
    filename = f"{username}_sentiment_analysis.txt"
    with open(filename, "w") as f:
        f.write("Sentiment Analysis Summary\n")
        for k, v in counts.items():
            f.write(f"{k.capitalize()}: {v}\n")
    print(f"Report saved to {filename}")

def main():
    print("Welcome to the Sentiment Analysis Chatbot!")
    name = get_valid_name()
    print(f"Hello, {name}! Type a sentence or a command (help for options).")

    while True:
        user_input = input("> ").strip()

        if user_input.lower() == "exit":
            break
        elif user_input.lower() in ["summary", "reset", "history", "help"]:
            execute_command(user_input.lower())
        else:
            show_processing_animation()
            analyze_sentiment(user_input)

    print("\nFinal Summary:")
    for k, v in counts.items():
        print(f"{k.capitalize()}: {v}")

    save_report(name)

if __name__ == "__main__":
    main()