#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 20:53:58 2026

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


# Bedtime Routine For Lou Lou
def lou_lou_bedtime(dog):
    # Run Into Bedroom And Climb On Steps
    # Is Benji Already On The Steps
    is_benji_on_steps = random.choice(["Yes", "No"])
    while is_benji_on_steps == "Yes":
        is_benji_on_steps = random.choice(["Yes", "No"])
        # Wait !
        print("Lou Lou has to wait for Benji to finish climbing the steps to bed!")
    # Climb Steps!
    print("Lou Lou has climbed the steps to bed!")
    
    # Is Daddy Here
    is_daddy_here = random.choice(["Yes", "No"])
    while is_daddy_here != "Yes":
        is_daddy_here = random.choice(["Yes", "No"])
        # Daddy Not Here!
        print("Daddy not here, so I can play on the bed!")
    # Daddy Here!
    print("Daddy here now!")
    
    # Line Up For A Treat!
    receive_treat = random.choice(["Yes", "No"])
    while receive_treat != "Yes":
        receive_treat = random.choice(["Yes", "No"])
        # No Treat!
        print("Daddy not got to me yet!")
        # Wait A Dog Minute
        time.sleep(DOG_MINUTE)
    # My Turn
    print("It's my turn, I get my bedtime treat!")
    
    # Is Daddy In Bed?
    daddy_in_bed = random.choice(["Yes", "No"])
    while daddy_in_bed != "Yes":
        daddy_in_bed = random.choice(["Yes", "No"])
        # Daddy Not In Bed Yet!
        print("Daddy not in bed yet!")
    # Daddy Now In Bed
    print("Daddy now in bed!")
    print("I can sneak onto the pillow next to him!")
    print("Now I can go to sleep!")
    
    
# Bedtime Routine For Benji
def benji_bedtime(dog):
    # Run Into Bedroom And Climb On Steps
    # Is Lou Lou Already On The Steps
    is_lou_lou_on_steps = random.choice(["Yes", "No"])
    while is_lou_lou_on_steps == "Yes":
        is_lou_lou_on_steps = random.choice(["Yes", "No"])
        # Wait !
        print("Benji has to wait for Lou Lou to finish climbing the steps to bed!")
    # Climb Steps!
    print("Benji has climbed the steps to bed!")
    
    # Is Daddy Here
    is_daddy_here = random.choice(["Yes", "No"])
    while is_daddy_here != "Yes":
        is_daddy_here = random.choice(["Yes", "No"])
        # Daddy Not Here!
        print("Daddy not here, so I can play on the bed!")
    # Daddy Here!
    print("Daddy here now!")
    
    # Line Up For A Treat!
    receive_treat = random.choice(["Yes", "No"])
    while receive_treat != "Yes":
        receive_treat = random.choice(["Yes", "No"])
        # No Treat!
        print("Daddy not got to me yet!")
        # Wait A Dog Minute
        time.sleep(DOG_MINUTE)
    # My Turn
    print("It's my turn, I get my bedtime treat!")
    
    # Is Daddy In Bed?
    daddy_in_bed = random.choice(["Yes", "No"])
    while daddy_in_bed != "Yes":
        daddy_in_bed = random.choice(["Yes", "No"])
        # Daddy Not In Bed Yet!
        print("Daddy not in bed yet!")
    # Daddy Now In Bed
    print("Daddy now in bed!")
    print("I can jump down and snuggle into a blanket next to the bed!")
    print("Now I can go to sleep!")  
    
    
# Bedtime Routine For Louie
def louie_bedtime(dog):
    # Run Into Bedroom And Jump On The Bed
    print("I'm Louie, I dont need steps, I can fly...")
    print("Watch me run and jump onto the bed!")
    
    # Is Daddy Here
    is_daddy_here = random.choice(["Yes", "No"])
    while is_daddy_here != "Yes":
        is_daddy_here = random.choice(["Yes", "No"])
        # Daddy Not Here!
        print("Daddy not here, so I can play on the bed!")
    # Daddy Here!
    print("Daddy here now!")
    
    # Line Up For A Treat!
    receive_treat = random.choice(["Yes", "No"])
    while receive_treat != "Yes":
        receive_treat = random.choice(["Yes", "No"])
        # No Treat!
        print("Daddy not got to me yet!")
        # Wait A Dog Minute
        time.sleep(DOG_MINUTE)
    # My Turn
    print("It's my turn, I get my bedtime treat!")
    
    # Is Daddy In Bed?
    daddy_in_bed = random.choice(["Yes", "No"])
    while daddy_in_bed != "Yes":
        daddy_in_bed = random.choice(["Yes", "No"])
        # Daddy Not In Bed Yet!
        print("Daddy not in bed yet!")
    # Daddy Now In Bed
    print("Daddy now in bed!")
    print("I can find my favourite spot and settle down on the bed!")
    print("Now I can go to sleep!")
    
    
# Bedtime Routine For Teddy
def teddy_bedtime(dog):
    
    # Is Daddy Here
    is_daddy_here = random.choice(["Yes", "No"])
    while is_daddy_here != "Yes":
        is_daddy_here = random.choice(["Yes", "No"])
        # Daddy Not Here!
        print("Daddy not here, so I sit and wait for him!")
        # Daddy Here!
    print("Daddy here now, he can pull the quilt back and let me jump on the bed")
    is_cover_moved = random.choice(["Yes", "No"])
    while is_cover_moved != "Yes":
        # Cover not moved
        is_cover_moved = random.choice(["Yes", "No"])
        print("Daddy not moved the cover yet!")
    # Cover moved
    print("Daddy moved the cover, now I can jump on the bed!")
    
    # Line Up For A Treat!
    receive_treat = random.choice(["Yes", "No"])
    while receive_treat != "Yes":
        receive_treat = random.choice(["Yes", "No"])
        # No Treat!
        print("Daddy not got to me yet!")
        # Wait A Dog Minute
        time.sleep(DOG_MINUTE)
    # My Turn
    print("It's my turn, I get my bedtime treat!")
    
    # Is Daddy In Bed?
    daddy_in_bed = random.choice(["Yes", "No"])
    while daddy_in_bed != "Yes":
        daddy_in_bed = random.choice(["Yes", "No"])
        # Daddy Not In Bed Yet!
        print("Daddy not in bed yet!")
    # Daddy Now In Bed
    print("Daddy now in bed!")
    print("I can sneak onto the pillow next to him!")
    print("Now I can go to sleep!")
    
# Bedtime Sleeping Spots (Called after toilet + lining up on bed for treats!) V2.0
def bedtime_sleep(dog):

    is_it_bedtime = random.choice(["Yes", "No"])
    if is_it_bedtime == "Yes":
        magic_words = random.choice(["Yes", "No"])
        while magic_words != "Yes":
            print(f"{dog}: Waiting for Daddy to say the magic words...")
            magic_words = random.choice(["Yes", "No"])
        print('Daddy: "Is it bedtime?"')
        print(f"{dog}: Yes! Time for bed!")
        go_toilet(dog)
        if dog == "Lou Lou":
            lou_lou_bedtime(dog)
        elif dog == "Benji":
            benji_bedtime(dog)
        elif dog == "Louie":
            louie_bedtime(dog)
        else:
            teddy_bedtime(dog)
    else:
        print(f"{dog}: Not bedtime yet.")

# Fill Food & Water
def fill_food_and_water(dog, check_type):
    # Check Food & Water
    if check_type == "Food":
        print("Daddy has filled the food back up!")
        bowl_has_food = "Yes"
        return bowl_has_food
    else:
        print("Daddy has filled the water back up!")
        bowl_has_water = "Yes"
        return bowl_has_water
    
   
# Is (dog) Hungry
def hungry(dog):
    bowl_has_food = random.choice(["Yes", "No"])
    if bowl_has_food == "No":
        fill_food_and_water(dog, "Food")
    done_eating = "No"
    while done_eating != "Yes":
        print("Chomp... Chomp...!")
        done_eating = random.choice(["Yes", "No"])
            

# Is (dog) Thirsty
def thirsty(dog):
    bowl_has_water = random.choice(["Yes", "No"])
    if bowl_has_water == "No":
        fill_food_and_water(dog, "Water")
    done_drinking = "No"
    while done_drinking != "Yes":
        print("Slurp... Slurp...!")
        done_drinking = random.choice(["Yes", "No"])
    
    
# Eat & Drink Main Routine
def eat_and_drink(dog):
    hungry_or_thirsty = random.choice(["Yes", "No"])

    if hungry_or_thirsty == "Yes":
        choice = random.choice(["Hungry", "Thirsty", "Both"])

        if choice == "Hungry":
            hungry(dog)
        elif choice == "Thirsty":
            thirsty(dog)
        else:
            done_both = "No"
            while done_both == "No":
                bowl_has_food = random.choice(["Yes", "No"])
                if bowl_has_food == "No":
                    print(f"{dog}: Food bowl is empty - calling Daddy!")
                    fill_food_and_water(dog, "Food")
                bowl_has_water = random.choice(["Yes", "No"])
                if bowl_has_water == "No":
                    print(f"{dog}: Water bowl is empty - calling Daddy!")
                    fill_food_and_water(dog, "Water")
                print(f"{dog}: Eating food & drinking water...")
                done_both = random.choice(["Yes", "No"])
            print(f"{dog}: Done eating & drinking!")
    else:
        print(f"{dog}: Not hungry or thirsty right now.")


# Benji Fake Poorly Paw
def benji_poorly_paw(dog):
    if dog == "Benji":
        want_fuss = random.choice(["Yes", "No"])
        if want_fuss == "Yes":
            print("Benji: Limping on a fake poorly paw for sympathy!")
            fuss = random.choice(["Yes", "No"])
            if fuss == "Yes":
                print("Benji: Daddy gives fuss and a treat - miraculous recovery!")
            else:
                print("Benji: Daddy isn't falling for it - switches to the other paw!")
        else:
            print("Benji: All four paws working fine right now.")


# Am I Louie
def louie_play(dog):
    if dog == "Louie":
        # Do I Want To Play?
        play = random.choice(["Yes", "No"])
        if play == "Yes":
            # Do I want my ball/box/both
            play_choice = random.choice(["Ball", "Box", "Both"])

            if play_choice == "Ball":
                done_ball = "No"
                while done_ball != "Yes":
                    print("Louie: Playing with my ball!")
                    done_ball = random.choice(["Yes", "No"])
                print("Louie: Done with my ball!")

            elif play_choice == "Box":
                done_box = "No"
                while done_box != "Yes":
                    print("Louie: Playing in my box!")
                    done_box = random.choice(["Yes", "No"])
                print("Louie: Done with my box!")

            else:
                # Play With Both (Ball first, then Box — just like your flowchart arrow!)
                done_ball = "No"
                while done_ball != "Yes":
                    print("Louie: Playing with my ball and box!")
                    done_ball = random.choice(["Yes", "No"])
                print("Louie: Done with my ball, now just the box!")

                done_box = "No"
                while done_box != "Yes":
                    print("Louie: Playing in my box!")
                    done_box = random.choice(["Yes", "No"])
                print("Louie: Done with my box too!")
        else:
            print("Louie: Doesn't want to play right now.")
     

# Am I Awake
def am_I_awake(dog):
    while True:
        awake = random.choice(["Yes", "No"])
        if awake == "No":
            print(f"{dog} still sleeping...")
        else:
            daddy_awake = random.choice(["Yes", "No"])
            if daddy_awake == "No":
                print("Daddy not awake yet, time for more sleep!")
            else:
                break
    out_of_bed = "No"
    while out_of_bed != "Yes":
        print(f"{dog} mobbing Daddy with kisses!")
        out_of_bed = random.choice(["Yes", "No"])
    print("Daddy managed to escape the mob, and is now out of bed!")


# Am I Benji
def am_i_benji(dog):
    if dog == "Benji":
        want_window = random.choice(["Yes", "No"])
        if want_window == "Yes":
            
    else:
        return
    
    
        
        