#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Name : shihtzu_life.py
@author: pooky2124
"""

import random, time

dogs = ["Lou Lou", "Benji", "Louie", "Teddy"]
DOG_MINUTE = 1

# Treat If Good
def treat(dog):
    good_dog = random.choice(["Yes", "No"])
    if good_dog == "Yes":
        print(f"Take Treat! {dog}")
    else:
        print(f"No treat this time! {dog}")

# Eat & Drink
def eat_food(dog):
    station = random.choice(["Bedroom", "Front Room"])
    other_station = "Front Room" if station == "Bedroom" else "Bedroom"
    print(f"{dog}: Checks {station} food bowl...")

    food_in_bowl = random.choice(["Yes", "No"])
    if food_in_bowl == "No":
        print(f"{dog}: {station} food bowl is empty — trots to {other_station}!")
        station = other_station
        food_in_bowl = random.choice(["Yes", "No"])
        if food_in_bowl == "No":
            print(f"{dog}: {station} food bowl is empty too — woofs at Daddy to fill it up!")

    done_food = "No"
    while done_food == "No":
        print(f"{dog}: Chomping food in the {station}...")
        bowl_empty = random.choice(["Yes", "No"])
        if bowl_empty == "Yes":
            print(f"{dog}: {station} food ran out mid-chomp — Daddy tops it up!")
        done_food = random.choice(["Yes", "No"])
    print(f"{dog}: Finished food in the {station}!")

def drink_water(dog):
    station = random.choice(["Bedroom", "Front Room"])
    other_station = "Front Room" if station == "Bedroom" else "Bedroom"
    print(f"{dog}: Checks {station} water bowl...")

    water_in_bowl = random.choice(["Yes", "No"])
    if water_in_bowl == "No":
        print(f"{dog}: {station} water bowl is dry — trots to {other_station}!")
        station = other_station
        water_in_bowl = random.choice(["Yes", "No"])
        if water_in_bowl == "No":
            print(f"{dog}: {station} water bowl is dry too — nudges bowl for Daddy!")

    done_water = "No"
    while done_water == "No":
        print(f"{dog}: Slurping water in the {station}...")
        bowl_empty = random.choice(["Yes", "No"])
        if bowl_empty == "Yes":
            print(f"{dog}: {station} water ran out mid-slurp — Daddy refills it!")
        done_water = random.choice(["Yes", "No"])
    print(f"{dog}: Finished water in the {station}!")



# Come Inside
def come_inside(dog):
    door_open = random.choice(["Yes", "No"])
    if door_open == "No":
        while door_open == "No":
            print(f"{dog}: Woof! Open the back door!")
            door_open = random.choice(["Yes", "No"])
        print(f"{dog}: Thanks Daddy!")
    else:
        print(f"{dog}: Back door is already open — walks straight inside!")

# Zoomies
def zoomies(dog):
    zoomies_mood = random.choice(["Yes", "No"])
    if zoomies_mood == "Yes":
        while zoomies_mood == "Yes":
            print(f"{dog}: Commence With Zoomies!")
            zoomies_mood = random.choice(["Yes", "No"])
        print(f"{dog}: I'm Done With Zoomies!")
    else:
        print(f"{dog}: Not in the mood for zoomies.")

# Lou Lou Dollies
def lou_lou_dollies(dog):
    if dog == "Lou Lou":
        want_dollies = random.choice(["Yes", "No"])
        if want_dollies == "Yes":
            tired_of_dollies = "No"
            while tired_of_dollies == "No":
                print("Lou Lou is playing with her dollies!")
                tired_of_dollies = random.choice(["Yes", "No"])
            print("Lou Lou is done playing with her dollies, they need feeding now")
        else:
            print("Lou Lou doesn't want to play with her dollies right now")

# Benji Poop Patrol (Only runs outside in go_toilet)
def benji_poop_patrol(dog):
    if dog == "Benji":
        want_poop = random.choice(["Yes", "No"])
        if want_poop == "Yes":
            while True:
                print("Benji: Look For Poop")
                find_poop = random.choice(["Yes", "No"])
                if find_poop == "No":
                    print("Benji: No Poop Found")
                    break
                else:
                    while True:
                        print("Benji: Eat Poop")
                        poop_eaten = random.choice(["Yes", "No"])
                        if poop_eaten == "Yes":
                            break
                    more_poop = random.choice(["Yes", "No"])
                    if more_poop == "No":
                        print("Benji: Full Up!")
                        break
        else:
            print("Benji: Not In The Mood For Poop")

# Benji Window
def benji_window(dog):
    if dog == "Benji":
        want_window = random.choice(["Yes", "No"])
        daddy_home = random.choice(["Yes", "No"])
        if want_window == "Yes" and daddy_home == "Yes":
            print("Benji: Tells Daddy he wants to go in the window!")
            lifted = random.choice(["Yes", "No"])
            if lifted == "Yes":
                print("Benji: Sitting in the window...")
                while True:
                    see_anyone = random.choice(["Yes", "No"])
                    if see_anyone == "Yes":
                        while True:
                            print("Benji: WOOF AT THEM!")
                            bored_or_gone = random.choice(["Yes", "No"])
                            if bored_or_gone == "Yes":
                                break
                    want_down = random.choice(["Yes", "No"])
                    if want_down == "Yes":
                        let_down = "No"
                        while let_down == "No":
                            print("Benji: Asking Daddy to be let down...")
                            let_down = random.choice(["Yes", "No"])
                        print("Benji: Back down on the floor!")
                        break
            else:
                print("Benji: Daddy didn't lift him up!")
        else:
            print("Benji: Not going in the window right now.")

# Benji Fake Poorly Paw
def benji_poorly_paw(dog):
    if dog == "Benji":
        want_fuss = random.choice(["Yes", "No"])
        if want_fuss == "Yes":
            print("Benji: Limping on a fake poorly paw for sympathy!")
            fuss = random.choice(["Yes", "No"])
            if fuss == "Yes":
                print("Benji: Daddy gives fuss and a treat — miraculous recovery!")
            else:
                print("Benji: Daddy isn't falling for it — switches to the other paw!")
        else:
            print("Benji: All four paws working fine right now.")

# Tired / Nap
def tired(dog):
    sleepy = random.choice(["Yes", "No"])
    if sleepy == "Yes":
        if dog == "Louie":
            print("Louie: Runs to Daddy's bed for a nap")
        else:
            print(f"{dog}: I'll sleep where I am")
        while True:
            print(f"{dog}: Sleeping...")
            time.sleep(DOG_MINUTE)
            enough_sleep = random.choice(["Yes", "No"])
            if enough_sleep == "Yes":
                print(f"{dog}: Awake now!")
                break
    else:
        print(f"{dog}: Not sleepy right now.")

# Louie Play
def louie_play(dog):
    if dog == "Louie":
        play = random.choice(["Yes", "No"])
        if play == "No":
            print("Louie: Doesn't Want To Play")
        else:
            play_choice = random.choice(["Both", "Ball", "Box"])
            if play_choice == "Both":
                while True:
                    print("Louie: Playing With Both Ball and Box")
                    done_ball = random.choice(["Yes", "No"])
                    done_box = random.choice(["Yes", "No"])
                    if done_ball == "Yes" and done_box == "Yes":
                        print("Louie: Done With Both!")
                        break
            elif play_choice == "Ball":
                while True:
                    print("Louie: Playing With Ball")
                    done_ball = random.choice(["Yes", "No"])
                    if done_ball == "Yes":
                        print("Louie: Done With Ball!")
                        break
            else:
                while True:
                    print("Louie: Playing With Box")
                    done_box = random.choice(["Yes", "No"])
                    if done_box == "Yes":
                        print("Louie: Done With Box!")
                        break

# Teddy Duster / Cardboard Box
def teddy_duster(dog):
    if dog == "Teddy":
        daddy_home = random.choice(["Yes", "No"])
        if daddy_home == "Yes":
            duster = random.choice(["Yes", "No"])
            if duster == "Yes":
                print("Teddy found a duster and ate it - Puke time!")
            else:
                print("No duster found - Teddy is sulking!")
        else:
            box = random.choice(["Yes", "No"])
            if box == "Yes":
                print("Daddy is out, time to destroy a cardboard Box")
            else:
                print("No cardboard Box Found, Time to annoy Mummy!")

# Go Toilet (Includes going outside and coming back in)
def go_toilet(dog):
    need_toilet = random.choice(["Yes", "No"])
    if need_toilet == "Yes":
        door_open = random.choice(["Yes", "No"])
        while door_open == "No":
            print(f"{dog}: Woof for Daddy to open the back door!")
            door_open = random.choice(["Yes", "No"])

        done_toilet = "No"
        while done_toilet == "No":
            print(f"{dog}: Going toilet...")
            done_toilet = random.choice(["Yes", "No"])

        need_zoomies = random.choice(["Yes", "No"])
        if need_zoomies == "Yes":
            zoomies(dog)

        if dog == "Benji":
            benji_poop_patrol(dog)

        come_inside(dog)
    else:
        print(f"{dog}: Doesn't need the toilet")

# Snuggles
def snuggles(dog):
    lap = random.choice(["Empty", "Occupied"])
    while lap == "Occupied":
        print(f"{dog}: Lap is occupied — waiting a dog minute...")
        time.sleep(DOG_MINUTE)
        bored = random.choice(["Yes", "No"])
        if bored == "Yes":
            print(f"{dog}: Got bored waiting and walked off!")
            return
        lap = random.choice(["Empty", "Occupied"])

    got_attention = "No"
    while got_attention == "No":
        print(f"{dog}: Trying to get Daddy's attention...")
        got_attention = random.choice(["Yes", "No"])

    print(f"{dog}: Jumps on Daddy's lap!")
    enough_snuggle = "No"
    while enough_snuggle == "No":
        print(f"{dog}: Snuggling with Daddy...")
        enough_snuggle = random.choice(["Yes", "No"])

    print(f"{dog}: Had enough snuggles — jumps off lap!")

# Bedtime Sleeping Spots (Called after toilet + lining up on bed for treats!)
def bedtime_sleep(dog):
    if dog == "Louie":
        print("Louie: Has a bedtime snuggle, then moves to his own spot on the bed. Zzz...")
    elif dog == "Lou Lou":
        print("Lou Lou: Has a bedtime snuggle, then goes back to Daddy's pillow. Zzz...")
    elif dog == "Benji":
        print("Benji: Has a bedtime drink of water.")
        daddys_room = random.choice(["Yes", "No"])
        if daddys_room == "Yes":
            print("Benji: Curls up on his blanket on Daddy's floor. Zzz...")
        else:
            print("Benji: Trots off to his own bed. Zzz...")
    elif dog == "Teddy":
        watching = random.choice(["Yes", "No"])
        if watching == "Yes":
            print("Teddy: Daddy is watching — goes to his own bed... for now. Zzz...")
        else:
            print("Teddy: Sneaks straight onto Daddy's pillow!")
            caught = random.choice(["Yes", "No"])
            if caught == "Yes":
                print("Teddy: Caught! Acts completely innocent. Zzz...")
            else:
                print("Teddy: Got away with it — fast asleep on Daddy's pillow! Zzz...")

# ==================== MAIN PROGRAM ====================
print("=== MORNING WAKE-UP ===")
for dog in dogs:
    print(f"--- Good Morning! {dog} is waking up! ---")
    enough_kisses = "No"
    while enough_kisses == "No":
        print(f"{dog}: Giving Daddy morning kisses!")
        enough_kisses = random.choice(["Yes", "No"])
    print(f"{dog}: Jumps off bed — ready to start the day!\n")

print("=== DAYTIME ADVENTURES ===")
activities = ["eat", "play", "toilet", "snuggle", "nap", "zoomies"]

for step in range(8):
    active_dog = random.choice(dogs)
    activity = random.choice(activities)
    print(f"[Turn {step + 1} — {active_dog}]")

    if activity == "eat":
        eat_and_drink(active_dog)
        treat(active_dog)
    elif activity == "play":
        if active_dog == "Teddy":
            teddy_duster(active_dog)
        elif active_dog == "Louie":
            louie_play(active_dog)
        elif active_dog == "Benji":
            benji_window(active_dog)
            benji_poorly_paw(active_dog)
        else:
            lou_lou_dollies(active_dog)
    elif activity == "toilet":
        go_toilet(active_dog)
    elif activity == "snuggle":
        snuggles(active_dog)
    elif activity == "nap":
        tired(active_dog)
    else:
        zoomies(active_dog)
    print()

print("=== BEDTIME ===")
print("1. Last toilet trip before bed:")
for dog in dogs:
    go_toilet(dog)

print("\n2. All four pups jump on Daddy's bed and line up for bedtime treats!")
for dog in dogs:
    print(f"Bedtime Treat for {dog}!")

print("\n3. Settling down for the night:")
for dog in dogs:
    bedtime_sleep(dog)
