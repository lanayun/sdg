import re, random
from colorama import Fore, init
import random
init(autoreset=True)
weathers = ["sunny","sunny","sunny","not cold","not hot","rainy/snowy"]

destinations = {
     "beaches": ["Bali", "Maldives", "Phuket"],
     "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
     "cities": ["Tokyo", "Paris", "New York"]
 }
jokes = [
     "Why don't programmers like nature? Too many bugs!",
     "Why did the computer go to the doctor? Because it had a virus!",
     "Why do travelers always feel warm? Because of all their hot spots!"
 ]

def weather(country):
    print(f"{Fore.YELLOW}the weather in {country} is {random.choice(weathers)}")


def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())


def recommend():
    print(f"{Fore.CYAN}TravelBot: beaches mountains or cities?")
    preference = input(Fore.YELLOW+"You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN+ f"TravelBot: how about {suggestion}?")
        print(Fore.CYAN+"travelbot: do you like it? (yes/no)")
        answer = input(Fore.YELLOW+"you: ").lower()

        if answer == "yes":
            print(Fore.GREEN+f"travelBot: awesome! enjoy {suggestion}")
            recommend()
        elif answer == "no":
            print(Fore.RED+"travelBot: lets try another one")
            recommend()        
        else:
            print(Fore.RED+"travelBot: i'll suggest again.")
            recommend()
    else:
        print(Fore.RED+"TravelBot: Sorry i dont have that type of destination")
    show_help()

def packing_tips():
    print(Fore.CYAN+"TravelBot: where to?")
    location = normalize_input(input(Fore.YELLOW+"You: "))
    print(Fore.CYAN+"TravelBot: how many days?")
    days = input(Fore.YELLOW+"you: ")
    
    print(Fore.GREEN+f"TravelBot: packing tips for {days} days in {location}:")
    print(Fore.GREEN+f"pack versatile clothes.")
    print(Fore.GREEN+f"bring chargers/adapters.")
    print(Fore.GREEN+f"check the weather forecast.")
    a =input(f"{Fore.CYAN}do you need to know the weather in {location}(yes/no)")
    if "yes" == a.lower():
        weather(location)
    else:
        pass

def tell_joke():
    print(Fore.YELLOW+f"TravelBot: {random.choice(jokes)}")

def show_help():
    print(Fore.MAGENTA+"\nIcan")
    print(Fore.GREEN+f"- suggest travel spots(say 'recommendation')")
    print(Fore.GREEN+f"- offer packing tips(say 'packing')")
    print(Fore.GREEN+f"- tell a joke (say'joke')")
    print(Fore.CYAN+f"- type 'exit' or 'bye' to end.\n")

def chat():

    print(Fore.CYAN+"hello! i'm travelbot.")
    name = input(Fore.YELLOW+"whats your name?")
    print(Fore.GREEN+f"nice to meet you {name}")
    show_help()
    while True:
        user_input = input(Fore.YELLOW+f"{name}: ")
        user_input = normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "pack" in user_input or "packing" in user_input:
            packing_tips()
        elif "joke"in user_input or "funny" in user_input:
            tell_joke()
        elif "exit"in user_input() or "break"in user_input:
            break
        else:
            print(Fore.RED+"TravelBot: could you rephrase?")
chat()