import time
import sys

def print_lyrics():
    lyrics = [
        "Dil jo tumhara hai",
        "Kaisa bechara Hai",
        "Maane na besharam,bilkul khatara hai..",
        "To kare dil beqaraar.",
        "Kyun karoon main tujhe pyaar"
    ]

    delays = [1.5, 1.5, 2.0, 1.8, 2.3]
    
    print("Bolo na kya kare?........:\n")
    time.sleep(1.4)
    
    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()  
            time.sleep(0.05) 
        print()  
        time.sleep(delays[i])


print_lyrics()
