import random
import time
from pathlib import Path
from os import environ
environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame

assets = Path(__file__).parent / "assets" # path to assets folder

pygame.init() # initializes pygame
# MADE BY CLOUDYDAY

# small def instead of spamming print
def nt():
    print()
    return

# opens file then reads and prints it
p = open(assets / "prescript.txt", "r")
content = p.read()
print(content)
time.sleep(1)
p.close()
# choose wtv u want
nt()

q = "WHAT DO YOU WISH TO DO?"

for letter in q:
    print(letter, end="", flush=True)
    time.sleep(0.02)

time.sleep(1)

nt()

print("1. Print a prescript")
print("2. Exit")

nt()

choice = int(input("> "))

nt()

# checks what u chose then does smth
if choice == 1:


    for letter in "WHAT GRADE OF PRESCRIPT DO YOU DESIRE?":
        print(letter, end="", flush=True)
        time.sleep(0.02)

    nt()
    grade = int(input("> "))

else:
    print("FAREWELL.")
    exit()

# opens the prescript file based on grade
files = {
    9: assets / "prescript9.txt",
    8: assets / "prescript8.txt",
    7: assets / "prescript7.txt",
    6: assets / "prescript6.txt",
    5: assets / "prescript5.txt",
    4: assets / "prescript4.txt",
    3: assets / "prescript3.txt",
    2: assets / "prescript2.txt",
    1: assets / "prescript1.txt"
}
f = open(files[grade], "r")
contentx = f.read()
f.close()

# splits content into lines and then filters empty lines
lines = contentx.splitlines()
non_empty_lines = [line for line in lines if line.strip() != ""]

# loads and plays beeper sound
beeper = pygame.mixer.Sound(assets / "beeper.mp3")
beeper.set_volume(0.5)
beeper.fadeout(1000)
beeper.play()

# chooses random line and then prints it
random_line = random.choice(non_empty_lines)
nt()
for letter in random_line:
    print(letter, end="", flush=True)
    time.sleep(0.03)
nt()

print("GRADE: ", grade, "   ", "XP: ", random.randint(1, 10) * 10) if grade >= 5 else print("GRADE: ", grade, "   ", "XP: ", random.randint(10, 20) * 10)

time.sleep(10)
