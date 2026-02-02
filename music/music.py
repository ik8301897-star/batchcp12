import time
import sys

YELLOW = "\033[33m"
RESET = "\033[0m"

def type_lyric(line, char_delay=0.07):   
    for char in line:
        print(f"{YELLOW}{char}{RESET}", end='', flush=True)
        time.sleep(char_delay)
    print() 

def print_lyrics():
    lyrics = [
       "Aaoge tum kabhi,",
       "meri jaan keh rahi ",
       "Gaayega yeh sama ",
       "Gaayegi yeh zameen",
       "Badlega yeh jahaan",
       "gaayega aasmaan",
       "Aaoge tum kabhi",
       "meri jaan keh rahi", 
    ]

  
    delays = [1.0, 1.3, 1.8, 1.5, 1.3, 1.4, 1.3, 1.1]

    print("Aaoge tum kabhi?:\n")
    time.sleep(0.8)

    for i, line in enumerate(lyrics):  
        type_lyric(line)
        time.sleep(delays[i])

print_lyrics()
