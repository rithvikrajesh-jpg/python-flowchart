def main():
    print("Welcome to the Color-Based Flowchart!")
    print("This flowchart will guide you based on your favorite color.\n")

    # Start of flowchart
    color = input("What is your favorite color? ").strip().lower()

    # Decision point 1: Check if color is red
    if color == "red":
        print("You chose red - the color of passion!")
        action = input("Do you want to 'explore' or 'relax'? ").strip().lower()
        if action == "explore":
            print("Great! Red energy drives you to adventure. Go on a hike!")
        elif action == "relax":
            print("Red can be intense. Try some deep breathing exercises.")
        else:
            print("Invalid choice. Try again next time!")

    # Decision point 2: Check if color is blue
    elif color == "blue":
        print("You chose blue - the color of calm!")
        mood = input("Are you feeling 'happy' or 'sad'? ").strip().lower()
        if mood == "happy":
            print("Blue happiness! Share your joy with friends.")
        elif mood == "sad":
            print("Blue sadness. Listen to soothing music.")
        else:
            print("Invalid mood. Blue skies ahead!")

    # Decision point 3: Check if color is green
    elif color == "green":
        print("You chose green - the color of nature!")
        activity = input("Do you prefer 'outdoors' or 'indoors'? ").strip().lower()
        if activity == "outdoors":
            print("Green outdoors! Go for a walk in the park.")
        elif activity == "indoors":
            print("Green indoors! Plant some herbs.")
        else:
            print("Invalid activity. Stay green!")

    # Default case
    else:
        print(f"You chose {color} - that's a unique choice!")
        print("Colors are beautiful in their diversity. Keep exploring!")

    print("\nEnd of flowchart. Thank you for participating!")

if __name__ == "__main__":
    main()
