import re, random
from colorama import Fore, init
init(autoreset=True)

dest = {
    "Beaches": ["Bali", "Maldive", "Phuket"],
    "Mountains": ["Himalayas", "Alps", "Rockies"],
    "cities": ["Tokyo", "Paris","New York"]
}
jokes = {

    "Too many bugs in nature!",
    "Computer has a virus!",
    "Too hot in summer!"
}

def norms(t): return re.sub(r"\s+", " ". t.strip().lower())
def recommended():
    p = norm (input(Fore.CYAN + "Beaches, Mountains or cities? "))
  
    if p in dest:
        s = random.choice(dest[p])
        if norm(input(Fore.GREEN + f"How about {s}? (yes/no): ")) == "yes":
          print(Fore.GREEN + f"Enjoy {s}!")
        else:recommend()
    else: print(Fore.RED + " I dont have that option.")

def pack():
   l = norm(input(Fore.CYAN + "Where to?"))
   d = input (Fore.CYAN + "Days?")
   print(Fore.GREEN + F"Tips for {d} days in {l}: clothes,charger,check weather!")

def joke(): print(Fore.YELLOW + random.choice(jokes))

def helpme():
      print(Fore.MAGENTA + "Say: recommened,packing,joking,joke, or exit")

def chat():
    print(Fore.CYAN + "Hi! Im Travelbot.")
    name = input(Fore.YELLOW + "Your name? ")
    helpme()
    while True:
    
        u = norm(input(Fore.YELLOW + f"{name}: "))
        if "recommend" in u: recommend()
        elif "pack" in u: pack()
        elif "joke" in u: joke()
        elif "help" in u: helpme()
        elif "exit" in u or "bye" in u: break 
        else: print(Fore.RED + "Try again !")
if __name__ == "__main__":
    chat()

          

    

