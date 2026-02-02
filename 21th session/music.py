import time
import sys

def print_lyrics():
    lyrics = [
        "Mere bina main, Rahne laga hoon",
        "Teri hawa mein, behne laga hoon",
        "Jaane main kaise,tera hua hoon",
        "Mujhe toh lagta hai,Main shayad tere",
        "dil ki duaa hoon,,haan",
        "tujhko jo Paaya"
    ]

    delays = [4.0, 3.0, 2.8, 3.0, 2.9,3.0]
    
    print("Mere bina Main ........:\n")
    time.sleep(3.0)
    
    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()  
            time.sleep(0.05) 
        print()  
        time.sleep(delays[i])


print_lyrics()
