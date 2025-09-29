import re, random
from colorama import Fore, init
from datetime import datetime

init(autoreset=True)
F = Fore
destinations = {
    "beaches": ["Hawaii", "Los Angles", "Spain"],
    "mountains": ["Himalyas", "Rocky Mountains", "Swiss Alps"],
    "cities": ["New York City", "Tokyo", "Paris"]
}

jokes = {
    "Why do programmers hate nature? It has too many bugs!",
    "Why did the computer go to the doctor? It had a virus!"
    "Why are travellers always warm? Because of all the hot spots!"
}

def norm(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def show_help():
    print (F.MAGENTA + "\nI can: ")
    print (F.GREEN + "- Suggest travel spots (say 'reccommendation') \n- Offer packing tips (say'packing) \n- Tell a joke (say 'joke')")
    print (F.CYAN + "Type 'exit' or 'bye' to end.\n")


def reccomend():
    print (F.CYAN + "Do you want to go to the beaches, mountains, or cities?")
    preference = input(F.YELLOW + "You: ")
    preference = norm(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print (F.GREEN + f"How about {suggestion}?")
        print (F.CYAN + "Do you like it? (yes/no)")
        answer = input(F.YELLOW + "You: ").lower

        if answer == "yes":
            print (F.GREEN + "Great! Have a good trip!")
        elif answer == "no":
            print (F.RED + "Lets try again.")
            reccomend()
        else:
            print (F.YELLOW + "Yes or no, please.")
            reccomend()
    else:
        print (F.RED + "Sorry, I don't have that desintation.")
    show_help()

def packing_tips():
    print(F.CYAN + "Where to?")
    location = norm(input(F.YELLOW + "You: "))
    print (F.CYAN + "How many days?")
    days = input(F.YELLOW + "You: ")

    print (F.GREEN + f"Packing time for {days} days in {location}: ")
    print (F.GREEN + "- Pack lots of clothes. \n- Bring chargers and adapters. \n- Check the weather forcast.")

def tell_joke():
        print(F.YELLOW + f"{random.choice(jokes)}")

def weather():
    today = datetime.today()
    month = today.month
    place = norm(input(F.YELLOW + "What continent are you going?"))

    if place == "north america" or "usa" or "europe" or "asia":
        if month == "12" or "1" or "2":
            print (F.CYAN + "It'll be winter there, pack some really thick clothes!")
        if month == "3" or "4" or "5":
            print (F.MAGENTA + "It'll be spring there, pack some lighter clothes!")
        if month == "6" or "7" or "8":
            print (F.YELLOW + "It'll be summer there, pack some light clothes and sunscreen!")
        if month == "9" or "10" or "11":
            print (F.LIGHTRED_EX + "It'll be autumn there, pack some thick clothes!")
        else: 
            print (F.RED + "Sorry, I don't know that place.")

    if place == "south america" or "australia" or "oceania" or "africa" or "new zealand":
        if month == "12" or "1" or "2":
            print (F.YELLOW + "It'll be summer there, pack some light clothes and sunscreen!")
        if month == "3" or "4" or "5":
            print (F.LIGHTRED_EX + "It'll be autumn there, pack some thick clothes!")
        if month == "6" or "7" or "8":
            print (F.CYAN + "It'll be winter there, pack some really thick clothes!")
        if month == "9" or "10" or "11":
            print (F.MAGENTA + "It'll be spring there, pack some lighter clothes!")
        else: 
            print (F.RED + "I don't know that place.")

def chat():
        name = input(F.CYAN + f"Hello! I'm Travel Guy.{F.YELLOW} What's your name?\n")
        print (F.GREEN +f"Nice to meet you, {name}!")

        show_help()

        while True:
            user_input = input(F.YELLOW + f"{name}: ")
            user_input = norm(user_input)

            if "reccomend" in user_input or "suggest" in user_input:
                reccomend()
            elif "pack" in user_input or "packing" in user_input:
                packing_tips()
            elif "joke" in user_input or "funny" in user_input:
                tell_joke()
            elif "help" in user_input:
                show_help()
            elif "weather" in user_input:
                weather()
            elif "exit" in user_input or "bye" in user_input:
                print(F.CYAN + "Safe Tavels! Bye!")
                break
            else:
                print(F.RED + "Could you say it differently?")

if __name__ == "_main_":
    chat()