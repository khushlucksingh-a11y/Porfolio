import random

# Sample truth and dare questions
truths = [
    "What is your biggest fear?",
    "Have you ever lied to your best friend?",
    "What is your most embarrassing moment?",
    "What's a secret you've never told anyone?",
    "Have you ever had a crush on someone in this room?"
]

dares = [
    "Do 10 push-ups.",
    "Sing a song loudly for 30 seconds.",
    "Act like a chicken for 1 minute.",
    "Text someone 'I love broccoli' and show the reply.",
    "Do your best celebrity impression."
]

# Get player names
def get_players():
    players = []
    print("Enter player names (type 'done' when finished):")
    while True:
        name = input("Player name: ").strip()
        if name.lower() == 'done':
            break
        elif name:
            players.append(name)
    return players

# Main game loop
def play_game(players):
    print("\n🎉 Let the game begin! 🎉")
    while True:
        current_player = random.choice(players)
        print(f"\nIt's {current_player}'s turn!")

        choice = input("Choose [T]ruth or [D]are (or type 'exit' to quit): ").strip().lower()

        if choice == 't':
            question = random.choice(truths)
            print(f"🧠 Truth: {question}")
        elif choice == 'd':
            task = random.choice(dares)
            print(f"🔥 Dare: {task}")
        elif choice == 'exit':
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice. Please choose 'T' or 'D'.")

# Run the game
if __name__ == "__main__":
    print("🎲 Welcome to Truth or Dare!")
    players = get_players()
    if len(players) < 2:
        print("Need at least 2 players to play.")
    else:
        play_game(players)