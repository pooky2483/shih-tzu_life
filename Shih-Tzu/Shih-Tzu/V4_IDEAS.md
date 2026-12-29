# Life of a Shih-Tzu — V4.0 Ideas

A parking lot for real-world dog curveballs so we can finish **V3.0** cleanly first without losing a single idea!

---

## The Unit Roster (Optional Pack Profile Data)
- **Lou Lou** (11, Mummy) — **Lieutenant**: the *real* boss of the pack
- **Benji** (10, Daddy) — **Brigadier (Para)**: on guard in the computer room window when he feels up to it (`.50 cal` / `7.62` woof for unsuspecting visitors to the other bungalows)
- **Louie** (9, Junior) — **Sgt RA** *(in memory of Dad)*: fearless jumper ("doesn't need steps, I can fly!")
- **Teddy** (9, Baby) — **Trooper RM**: tough as a Royal Marine (chunky half Staffie / half Shih-Tzu)
- **Angel** (17, Cat) — **Intelligence Corps**: always out on classified night missions *(optional cameo!)*

---

## 1. Shared House Toy Scoreboard (State Flags & Counters)
Instead of each dog keeping a private count, track toys at the **house level** so every routine sees the same world:

- **Louie's 8 Balls** (total always = `8`):
  - Loose inside the house *(counter)*
  - Inside Louie's **1 box** *(counter, `0`–`8`)*
  - Outside in the garden *(counter — waits for Daddy's poop run!)*
  - In Louie's mouth *(Yes/No flag)*
  - In Teddy's mouth *(Yes/No flag)*
- **Lou Lou's Dollies** (same pattern!):
  - Inside vs. carried outside vs. dropped in the garden vs. still in her mouth

*(Design note: a **flag** works for one thing like "is Louie in the box?" or "holding a ball?", while a **counter** works for multiples like the 8 balls — just like lives/ammo on a C16.)*

---

## 2. Updates to Existing Routines
- **Teddy (`Am I Teddy` / `teddy_play`)**: Can play with a **loose** ball (`balls_loose > 0`) or try to **steal Louie's ball** (`louie_has_ball == Yes`), and can take a ball outside and leave it there [0.1.2].
  - **Never** touches balls inside Louie's box (`balls_in_box`) — he has never shown any interest in the box, and being half Staffie, the opening is too small for him to fit through anyway [0.1.2].
  - If his ball gets **trapped in the quilt**, he rags the quilt about and rips it until the ball is found [0.1.2]!
- **`louie_play(dog)`**: Track `louie_in_box` (`Yes/No`) and `louie_has_ball` (`Yes/No`) [0.1.2].
  - Can go into the box **just to chill** (without a ball) [0.1.2].
  - Can **abandon both ball and box**, leaving the ball safely inside (`balls_in_box + 1`, `louie_in_box = No`, `louie_has_ball = No`) where Teddy can't get it [0.1.2].
  - Can take a ball outside and leave it in the garden [0.1.2].
  - If his ball gets **trapped in the quilt**, he paws it, gets frustrated, and barks at it until Daddy comes to check and Louie signals where it is [0.1.2].
- **`lou_lou_dollies(dog)`**: Can take a dolly outside; brings it back inside if nothing distracts her, otherwise leaves it in the garden [0.1.2].
  - Sometimes her dolly gets **stuck between something**, so she stands there barking at it until Daddy investigates and finds the trapped dolly [0.1.2]!
- **`go_toilet(dog)` & `come_inside(dog)`**: Carry a toy outside, possibly drop it if distracted, bring it back in if still holding it — plus weather & firework checks below [0.1.2].
- **`benji_poop_patrol(dog)`**: Optional crossover if Daddy's poop run clears the garden before Benji gets out there [0.1.2]!
  - *(Note: Benji used to go in Louie's box, but has grown out of it now — no box logic needed for him [0.1.2].)*

---

## 3. New Routines
- **`daddy_poop_run()`**: goes into the garden to clear poop **and** rescues any stray balls and dollies left outside, returning them inside.
- **`daddy_to_shed()`**: Daddy goes to the shed to get something and **calls `daddy_poop_run()`** while he's out there *(function reuse!)*.
- **`daddy_to_kitchen()`**: babies follow Daddy into the kitchen → either go to the back door to signal they want the toilet (`Yes/No`) or just play with Daddy.
- **`daddy_check_barking()`**: shared routine! Daddy hears barking, comes to investigate, and finds out why (e.g. Louie signalling to his ball trapped in the quilt, or Lou Lou with her dolly stuck between something — or Benji on window guard duty!).
- *(Optional cameo)* **`angel_night_ops()`**: Angel slipping out on secret night missions and returning when she feels like it.
- *(Optional cameo)* **`benji_window_guard()`**: Benji on computer room window watch (only when he feels up to it!).

---

## 4. World, Weather & Memory State
- **Environment flags**:
  - `is_raining` (`Yes/No`)
  - `is_dark` (`Yes/No`)
  - `fireworks` (`Yes/No`)
- **Rain rule**: if it's raining, the babies won't go outside and end up going on the **kitchen lino** instead *(which is ok!)*.
- **Benji's firework memory (countdown timer)**:
  - Won't go out to the toilet when fireworks are going off.
  - Knock-on effect: for a **few weeks afterwards** (e.g. a day counter that ticks down by `1` each day), Benji still refuses to go out in the **dark** because he thinks dark = fireworks.

---

## Suggested Order of Attack
1. **Finish V3.0 first** so the whole pack runs a full day:
   - `Am I Awake` (`am_I_awake(dog)`)
   - `Am I Benji`
   - `Am I Teddy`
   - `def benji_poorly_paw(dog)` *(needs its flowchart!)*
   - `Main`
2. **Start V4.0** one piece at a time:
   - Add the shared toy scoreboard (8 balls + dollies)
   - Add `daddy_poop_run` & `daddy_to_shed`
   - Add `daddy_to_kitchen` & weather flags
   - Add Benji's firework countdown timer
   - Optional: pack profile records & Angel's night ops cameo
