import random
import time
from pathlib import Path
from os import environ
environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame

assets = Path(__file__).parent / "assets" # path to assets folder

pygame.init() # initializes pygame

beeper = pygame.mixer.Sound(assets / "beeper.mp3")
beeper.set_volume(0.5)

beeper2 = pygame.mixer.Sound(assets / "beeper2.wav")
beeper2.set_volume(0.5)

boom = pygame.mixer.Sound(assets / "boom.mp3")
boom.set_volume(0.5)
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

# asks ur name for easter eggs lol
print("WHAT IS YOUR NAME?")
name = input("> ")

# name thingy
if name.casefold() == "rien":
    ri = open(assets / "Greetings" / "rien.txt")
    grien = ri.read().splitlines()
    for letter in random.choice(grien):
        print(letter, end="", flush=True)
        time.sleep(0.03)
        ri.close()

if name.casefold() == "yan":
    ya = open(assets / "Greetings" / "yan.txt")
    gyan = ya.read().splitlines()
    for letter in random.choice(gyan):
        print(letter, end="", flush=True)
        time.sleep(0.03)
        ya.close()

if name.casefold() in {"gloria", "esther", "hubert", "sora", "an index proxy"}:
    so = open(assets / "Greetings" / "sora.txt")
    gsora = so.read().splitlines()
    for letter in random.choice(gsora):
        print(letter, end="", flush=True)
        time.sleep(0.03)
        so.close()

if name.casefold() == "moirai":
    mo = open(assets / "Greetings" / "moirai.txt")
    gmoirai = mo.read().splitlines()
    for letter in random.choice(gmoirai):
        print(letter, end="", flush=True)
        time.sleep(0.03)
        mo.close()

if name.casefold() == "hermes":
    he = open(assets / "Greetings" / "hermes.txt")
    ghermes = he.read().splitlines()
    for letter in random.choice(ghermes):
        print(letter, end="", flush=True)
        time.sleep(0.03)
    
    time.sleep(2)
    exit()    
    
if name.casefold() == "ryoshu":
    print("...")
    time.sleep(2)
    exit()

# choose wtv u want 
beeper2.play()

nt()
nt()
q = "WHAT DO YOU WISH TO DO?"

for letter in q:
    print(letter, end="", flush=True)
    time.sleep(0.02)

time.sleep(1)
nt()

print("1. Print a Prescript")
print("2. Print a Prescript no matter the grade (TBA!!!)")
print("3. Exit")

nt()

choice = int(input("> "))

nt()

# checks what u chose then does smth
beeper2.play()

if choice == 1:

    for letter in "WHAT GRADE OF PRESCRIPT DO YOU DESIRE?":
        print(letter, end="", flush=True)
        time.sleep(0.02)

    nt()
    grade = int(input("> "))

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

# chooses random line and then prints it
    for letter in "To ", name:
        print(letter, end="", flush=True)
        time.sleep(0.05)

    nt()
    nt()
    beeper.play()

    random_line = random.choice(non_empty_lines)

    for letter in random_line:
        print(letter, end="", flush=True)
        time.sleep(0.03)

    nt()

    print("GRADE: ", grade, "   ", "XP: ", random.randint(1, 10) * 10) if grade >= 5 else print("GRADE: ", grade, "   ", "XP: ", random.randint(10, 20) * 10)

    time.sleep(10)

if choice == 2:
    print("*Your Index Beeper started vibrating, then burning and in the end, it exploded...* (tba lol)")
    boom.play()
    time.sleep(3)

if choice == 3:
    print("FAREWELL.")
    time.sleep(2)
    exit()
