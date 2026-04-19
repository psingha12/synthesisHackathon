import random

topics = {
    "1": {
        "name": "IP Addresses",
        "explanation": """
  Every device on a network has a unique address called an IP address.
  It works just like a home address — it tells the network where to deliver data.

  Example: 192.168.1.1

  Without an IP address, devices wouldn't know where to send or receive data.
        """
    },
    "2": {
        "name": "Packets",
        "explanation": """
  When you send data over the internet, it gets broken into small chunks called packets.

  Each packet carries:
    - A piece of your data
    - Where it came from (source IP)
    - Where it's going (destination IP)

  Think of it like mailing a book one page at a time.
  The pages travel separately and get reassembled at the destination.
        """
    },
    "3": {
        "name": "Routers",
        "explanation": """
  A router is a device that forwards packets toward their destination.

  Every time a packet arrives at a router, the router reads the destination
  address and decides which direction to send it next.

  Your home wifi router does this — it connects your devices to the internet
  and directs traffic back and forth.
        """
    },
    "4": {
        "name": "TTL (Time To Live)",
        "explanation": """
  Every packet has a TTL counter — a number that starts at something like 64.

  Each time the packet passes through a router, TTL drops by 1.
  If TTL reaches 0, the packet is discarded.

  This prevents lost packets from bouncing around the internet forever.

  Example:
    Start:    TTL = 4
    Router 1: TTL = 3
    Router 2: TTL = 2
    Router 3: TTL = 1
    Router 4: TTL = 0 → packet dropped
        """
    },
    "5": {
        "name": "DNS",
        "explanation": """
  DNS stands for Domain Name System.
  It translates a website name into an IP address.

  When you type google.com your computer asks a DNS server:
  "What is the IP address for google.com?"
  The DNS server replies with something like 142.250.80.46
  and your computer connects to that address.

  Without DNS you'd have to memorize IP addresses for every website.
        """
    },
}

quiz_questions = [
    {
        "question": "What does IP stand for?",
        "options": ["A) Index Page", "B) Internet Protocol", "C) Input Port", "D) Internal Process"],
        "correct": "b",
        "explanation": "IP stands for Internet Protocol. It defines the address format used to identify devices on a network, like 192.168.1.1."
    },
    
    {
        "question": "What is a packet?",
        "options": ["A) A type of router", "B) A DNS server", "C) A small chunk of data sent over a network", "D) A wifi signal"],
        "correct": "c",
        "explanation": "Data is broken into small chunks called packets before being sent. They travel independently and are reassembled at the destination."
    },
    {
        "question": "What does a router do?",
        "options": ["A) Stores your files", "B) Forwards packets toward their destination", "C) Translates domain names", "D) Encrypts your data"],
        "correct": "b",
        "explanation": "A router reads the destination address on each packet and decides which direction to forward it — like a postal sorting office."
    },
    {
        "question": "What happens when a packet's TTL reaches 0?",
        "options": ["A) It speeds up", "B) It gets duplicated", "C) It is discarded", "D) It loops back to the start"],
        "correct": "c",
        "explanation": "When TTL hits 0 the packet is dropped. This stops lost packets from bouncing around the internet forever."
    },
    {
        "question": "What does DNS do?",
        "options": ["A) Speeds up your wifi", "B) Encrypts your data", "C) Assigns router addresses", "D) Translates domain names to IP addresses"],
        "correct": "d",
        "explanation": "DNS is like the internet's phone book. It translates google.com into an IP address like 142.250.80.46 so your computer knows where to connect."
    },
]


def divider():
    print("\n" + "─" * 45 + "\n")

def pause():
    input("  Press Enter to continue...")


def welcome():
    divider()
    print("  Welcome to NetIQ!")
    print("  Learn the basics of computer networking,")
    
    print("  then test yourself with a short quiz.")
    divider()
    pause()


def topic_menu():
    while True:
        divider()
        print("  What would you like to learn?\n")
        for key, topic in topics.items():
            print(f" {key}. {topic['name']}")
        print("  6. Learn all topics")
        print("  7. Skip to quiz")
        print("  8. Quit")

        choice = input("\n  Enter a number: ").strip()

        if choice in topics:
            show_topic(choice)
        elif choice == "6":
            learn_all()
        elif choice == "7":
            run_quiz()
            return
        elif choice == "8":
            quit_game()
        else:
            print("\n Please enter a number from the menu.")


def show_topic(key):
    topic = topics[key]
    divider()
    print(f" {topic['name']}")
    divider()
    print(topic["explanation"])
    pause()


def learn_all():
    for key in topics:
        divider()
        print(f"  {topics[key]['name']}")
        divider()
        print(topics[key]["explanation"])
        pause()
    divider()
    print("  All done! Ready for the quiz?")
    choice = input("  Enter y for yes or any key to go back: ").strip().lower()
    if choice == "y":
        run_quiz()


def run_quiz():
    divider()
    print("  Quiz time! 5 questions.")
    print("  You'll see an explanation after each answer.")
    divider()
    pause()

    questions = quiz_questions.copy()
    random.shuffle(questions)
    score = 0

    for i, q in enumerate(questions):
        divider()
        
        print(f"  Question {i + 1} of {len(questions)}\n")
        print(f"  {q['question']}\n")
        
        for opt in q["options"]:
            print(f"    {opt}")

        while True:
            answer = input("\n  Your answer (a/b/c/d): ").strip().lower()
            if answer in ("a", "b", "c", "d"):
                
                break
            print("  Please enter a, b, c, or d.")

        if answer == q["correct"]:
            print("\n Correct!")
            score += 1
        else:
            correct_text = q["options"][ord(q["correct"]) - ord("a")]
            print(f"\n Incorrect. The right answer was: {correct_text}")

        print(f"\n  Explanation: {q['explanation']}")
        pause()

    show_results(score, len(questions))


def show_results(score, total):
    divider()
    
    print(f"  Your score: {score} / {total}\n")

    if score == total:
        print("  Perfect! You really know your networking.")
    elif score >= 3:
        print("  Nice work! Review the topics and try again to get 5/5.")
    else:
        print("  Keep studying — go back through the topics and retry!")

    divider()
    print("  1. Retake quiz")
    print("  2. Back to topics")
    print("  3. Quit")

    choice = input("\n  Enter a number: ").strip()
    if choice == "1":
        run_quiz()
    elif choice == "2":
        topic_menu()
    else:
        quit_game()


def quit_game():
    divider()
    print("  Thanks for playing NetIQ!")
    divider()
    exit()


welcome()

topic_menu()

