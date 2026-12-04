---
title: Asteroids in Python
layout: project
date: 2026-12-04
tags: [python, project]
excerpt: "Write a space shooting game in Python with pygame. Fly your spaceship, blast the asteroids into smaller and smaller pieces, and clear the screen to reach the next level!"
---

<section markdown="1">

<div class="callout callout--important" markdown="1">
Important! Before you get started, make sure you have Python and pygame set up on your computer: [Set up Python and pygame]({% link _posts/2026-10-03-set-up-pygame.md %})
</div>

In this project you'll make **Asteroids**, one of the oldest and most famous arcade games, in **Python**, using a library called **pygame**. You fly a spaceship around space, and shoot at giant rocks. Every time you hit a rock, it splits into two smaller ones. When the pieces are small enough, one more hit makes them disappear completely.

Clear all of the rocks off the screen to get to the next level. Level 1 starts with **1** rock, level 2 starts with **2** rocks, and so on. How far can you get?

If you've made [Racecar in Python]({% link _posts/2026-10-04-python-racecar-project.md %}), some of this will feel familiar - the spaceship turns and moves in a very similar way to the car.

Don't worry if you've never written Python before. Each step tells you exactly what to type, and where.

---

</section>
<section markdown="1">

## 💾 Step 1: Download the starter project

Download the starter project and unzip it:

<p>
    <a href="/assets/zip/python-asteroids-project/asteroids.zip" class="btn btn--large btn--primary">💾 Download the starter project (zip)</a>
</p>

You'll get a folder called **asteroids** with one file in it:

* **asteroids.py** - the code for the game. This is the file you'll be changing.

There aren't any pictures this time. Just like in the original arcade game, everything is drawn with lines, by the code.

Open **asteroids.py** in Thonny, and click the green **Run** button (or press **F5**).

A black window should open, with a little white spaceship in the middle, pointing up. It can't move yet, and there aren't any asteroids - that's what you're going to code!

---

</section>
<section markdown="1">

## 🔍 Step 2: Have a look around the code

Open **asteroids.py** and have a read through it. Any line starting with a **#** is a *comment*. Python ignores comments - they're notes for the people reading the code.

At the top are the **settings**: how big the window is, and the colours of everything.

Near the bottom is the **game loop**. It starts with `while running:`, and everything indented underneath it happens again and again, **60 times a second**, until the game ends. It's just like a **forever** block in Scratch.

Where the ship is gets stored in a **Vector2**, called `ship_position`. Vector2 is short for *2D vector*. A vector has an **x** part (how far across) and a **y** part (how far down). We'll use Vector2s for *where* things are, and also for which way they're *going*, and how fast.

⚠️ **Watch out**: this isn't quite the same as Scratch! In Scratch, **x: 0, y: 0** is the middle of the stage, and **y** goes *up*. In pygame, **0, 0** is the *top-left* corner of the window, and **y** goes *down*.

That's why the angles are different from Scratch too. An angle of **0** means the ship is pointing right, and the angle goes round *clockwise*, so **90** is down, **180** is left, and **270** is up.

The `draw_ship` function draws the ship. A function is a set of instructions with a name, a bit like a custom block in Scratch. It works out where the ship's 4 corners go, by turning a vector to each corner round by `ship_angle`, and then joins the corners up with lines.

* *Try changing `ship_angle = 270` to **0**, and run the game again. Which way is the ship pointing now? What about **45**? (Change it back to **270** afterwards.)*
* *Can you make the ship bigger? Hint: look at the numbers in the `draw_ship` function.*

---

</section>
<section markdown="1">

## 🔄 Step 3: Turn the ship

Let's use the left and right arrows to turn the ship. Find the comment that says `# --- 2. Update the game (move things around) ---`, and add the new code underneath it, so it looks like this:

```python
    # --- 2. Update the game (move things around) ---

    # Which keys are being held down right now?
    keys = pygame.key.get_pressed()

    # Left and right arrows: turn the ship.
    if keys[pygame.K_LEFT]:
        ship_angle = ship_angle - 4
    if keys[pygame.K_RIGHT]:
        ship_angle = ship_angle + 4
```

⚠️ **Important**: in Python, the spaces at the start of each line really matter! They're how Python knows which code is *inside* the game loop - a bit like the way Scratch blocks fit inside a **forever** block. Make sure your new lines start with exactly 4 spaces, lined up with the comment above them. The lines inside each **if** need another 4 spaces on top of that.

`pygame.key.get_pressed()` checks which keys are being held down right now, a bit like the **key pressed?** block in Scratch.

Adding to the angle turns the ship clockwise, which is to the right, and taking away turns it to the left. You don't need to change the drawing code at all - `draw_ship` already uses `ship_angle`.

Run the game, and spin the ship round with the arrow keys.

* *What happens if you turn by **10** instead of **4**? What about **1**?*

---

</section>
<section markdown="1">

## 🚀 Step 4: Fire the engine

Now let's make the ship fly. In space there's nothing to slow you down, so once the ship gets going, it keeps on going - even if it turns round! The only way to stop is to turn round and fire the engine the other way.

To make that work, we need to remember how fast the ship is going, and which way. That's another Vector2. Add this underneath `ship_angle = 270`, in the part of the code that sets up the game:

```python
# How fast the ship is going, and which way. It starts off still.
ship_speed = pygame.Vector2(0, 0)
```

Then add this to the game loop, underneath the code that turns the ship:

```python
    # Up arrow: fire the engine, to push the ship the way it's facing.
    if keys[pygame.K_UP]:
        ship_speed = ship_speed + pygame.Vector2(0.1, 0).rotate(ship_angle)

    # Move the ship.
    ship_position = ship_position + ship_speed
```

`pygame.Vector2(0.1, 0)` is a tiny vector pointing right. `.rotate(ship_angle)` turns it so that it points the same way as the ship. Then we add it on to `ship_speed`, which gives the ship a little push in the direction it's facing.

When you add two Vector2s together, pygame adds the **x** parts together, and the **y** parts together. So `ship_position + ship_speed` moves the ship along the `ship_speed` vector.

Run the game, and try flying around. Uh-oh - it's really hard to stop! And if you fly off the edge of the window, the ship is gone forever. Let's fix those one at a time.

First, let's make the ship slow down a tiny bit on its own. Real space doesn't work like this, but it makes the game much easier to play. Add this underneath the code for the up arrow, *above* the code that moves the ship:

```python
    # Slow the ship down a tiny bit, so it doesn't go on forever.
    ship_speed = ship_speed * 0.98
```

Multiplying a Vector2 by **0.98** makes the vector a little bit smaller, but keeps it pointing the same way. So each time round the game loop, the ship keeps **98%** of its speed. That also gives the ship a top speed, because the faster it goes, the more speed it loses each time.

<details markdown="1">
<summary>🤓 Want to know how <code>rotate</code> works it out? (You don't need this to finish the game!)</summary>

When the vector points to the right, it's easy: it goes **0.1** across, and **0** down. But when it's pointing at an angle, some of it goes across, and some goes down. The vector, the "across" part and the "down" part make a right-angled triangle.

Mathematicians worked out long ago how the sides of a triangle like this depend on the angle, and gave the answers names:

* **cos** (short for *cosine*) is how much of the vector goes **across**. At **0** degrees it's **1** (all of it), and at **90** degrees it's **0** (none of it).
* **sin** (short for *sine*) is how much of the vector goes **down**. At **0** degrees it's **0**, and at **90** degrees it's **1**.

So `pygame.Vector2(0.1, 0).rotate(ship_angle)` is really doing this:

```python
across = 0.1 * math.cos(math.radians(ship_angle))
down = 0.1 * math.sin(math.radians(ship_angle))
```

(To use these yourself, you'd need `import math` at the top of your code. `math.radians` is there because Python's **sin** and **cos** measure angles in *radians* instead of degrees. A full turn is about **6.28** radians, instead of **360** degrees.)

You'll learn about **sin** and **cos** in maths at school, where it's called **trigonometry**.

</details>

* *What happens if you change **0.1** to **0.5**?*
* *What happens if you change **0.98** to **1**? What about **0.9**?*

---

</section>
<section markdown="1">

## 🌀 Step 5: Wrap around the edges

In Asteroids, when something flies off one edge of the window, it comes straight back on at the opposite edge. If you fly off the right-hand side, you come back on at the left. The rocks will do this too, so let's write a function that we can use for both of them.

Find the comment that says `# (You'll write more functions here.)`, and add this function underneath it:

```python
def wrap_around(position):
    # If something goes off one edge of the window, bring it back on at the
    # opposite edge.
    position.x = position.x % WIDTH
    position.y = position.y % HEIGHT
```

The **%** sign works out the *remainder* when you divide one number by another. For example, **805 % 800** is **5**, because 800 goes into 805 once, with 5 left over. So if the ship goes **5** pixels past the right-hand edge, `%` brings it back to **5** pixels in from the left-hand edge.

It works for the other edge too: **-5 % 800** is **795**. So if the ship goes **5** pixels past the left-hand edge, it comes back **5** pixels in from the right-hand edge. And if the ship is already in the window, `%` doesn't change it at all - try working out **300 % 800**.

Now we need to use the function. Add this line underneath the code that moves the ship:

```python
    wrap_around(ship_position)
```

Run the game, and fly off the edge of the window. You should come back on at the other side!

* *What do you think **1000 % 800** is? Check it in the **Shell** part of Thonny, by typing `1000 % 800` and pressing **Enter**.*

---

</section>
<section markdown="1">

## 💥 Step 6: Fire bullets

Now for some bullets! There could be lots of bullets flying around at once, so we'll keep them in a **list**. Add this to the setup part, underneath `ship_speed`:

```python
# All of the bullets that have been fired.
bullets = []
```

`bullets = []` makes an empty list.

We want to fire one bullet each time the space bar is *pressed*, not lots of bullets while it's *held down*. So instead of `get_pressed`, we'll use an **event**, like the Esc key does. Add this to the events part of the game loop, underneath the code for the Esc key:

```python
        # The space bar was pressed: fire a bullet from the nose of the ship.
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bullet = {
                "position": ship_position + pygame.Vector2(15, 0).rotate(ship_angle),
                "speed": pygame.Vector2(8, 0).rotate(ship_angle),
                "time_left": 60,
            }
            bullets.append(bullet)
```

Each bullet needs to know three things: where it is, which way it's going and how fast, and how much longer it's got before it disappears. In Scratch, each clone can have its own variables. In Python, we can bundle some variables together with a **dictionary**.

A dictionary goes inside curly brackets **{ }**. Each variable in it has a name, in quotes, then a **:**, then its value. To get one of the values back out of the dictionary, you put its name in square brackets, like `bullet["speed"]`.

* The bullet's **position** starts at the nose of the ship - the same place `draw_ship` puts the nose.
* Its **speed** is a vector **8** pixels long, pointing the same way as the ship.
* `bullets.append(bullet)` adds the new bullet to the end of the list.

Next, we need to move the bullets. Add this to the update part, underneath `wrap_around(ship_position)`:

```python
    # Move the bullets. Each bullet only lasts for 60 frames (1 second).
    for bullet in bullets[:]:
        bullet["position"] = bullet["position"] + bullet["speed"]
        bullet["time_left"] = bullet["time_left"] - 1
        if bullet["time_left"] == 0:
            bullets.remove(bullet)
```

`for bullet in bullets[:]:` goes through the bullets one at a time, and runs the indented code underneath for each one. It moves the bullet, and takes **1** off its `time_left`. When that gets down to **0**, `bullets.remove(bullet)` takes it out of the list. The bullets don't wrap around the edges like the ship does - if one flies out of the window, it just carries on out of sight until its time runs out.

Why `bullets[:]`, and not just `bullets`? Python gets muddled if you take things out of a list while you're going through it, and can skip some of them. `[:]` makes a copy of the list, so we go through the copy, and take bullets out of the real list.

Last of all, let's draw the bullets. Add this to the drawing part, just *above* `# Draw the ship.`:

```python
    # Draw every bullet, as a small dot.
    for bullet in bullets:
        pygame.draw.circle(screen, BULLET_COLOUR, bullet["position"], 2)
```

`pygame.draw.circle` needs to know where to draw, what colour, where the middle of the circle goes, and its **radius** - how far it is from the middle to the edge.

Run the game, and press the space bar to fire!

<details markdown="1">
<summary>😕 Stuck? Here's what the update part of your game loop should look like now</summary>

```python
    # --- 2. Update the game (move things around) ---

    # Which keys are being held down right now?
    keys = pygame.key.get_pressed()

    # Left and right arrows: turn the ship.
    if keys[pygame.K_LEFT]:
        ship_angle = ship_angle - 4
    if keys[pygame.K_RIGHT]:
        ship_angle = ship_angle + 4

    # Up arrow: fire the engine, to push the ship the way it's facing.
    if keys[pygame.K_UP]:
        ship_speed = ship_speed + pygame.Vector2(0.1, 0).rotate(ship_angle)

    # Slow the ship down a tiny bit, so it doesn't go on forever.
    ship_speed = ship_speed * 0.98

    # Move the ship.
    ship_position = ship_position + ship_speed
    wrap_around(ship_position)

    # Move the bullets. Each bullet only lasts for 60 frames (1 second).
    for bullet in bullets[:]:
        bullet["position"] = bullet["position"] + bullet["speed"]
        bullet["time_left"] = bullet["time_left"] - 1
        if bullet["time_left"] == 0:
            bullets.remove(bullet)
```

</details>

* *Can you make the bullets go faster, or last for longer?*
* *Can you make the bullets bigger?*
* *Extra challenge: in the original arcade game, bullets wrap around the edges of the screen too. Can you make yours do that? Hint: you've already written a function that does it!*

---

</section>
<section markdown="1">

## 🪨 Step 7: Add an asteroid

Time for something to shoot at! Each rock is a dictionary too, and it will start off going in a random direction. To pick a random direction, we need Python's **random** library. Add this line at the very top of the code, underneath `import pygame`:

```python
import random
```

We'll be making lots of rocks, so let's write a function that makes one. Add this underneath the `wrap_around` function:

```python
def make_rock(position, size):
    # A rock is a dictionary: a bundle of variables that belong together.
    rock = {
        # Where the rock is. We make a copy of the position, so that every
        # rock has its own.
        "position": pygame.Vector2(position),
        # Which way the rock is going, and how fast: a vector pointing right,
        # turned to face a random direction.
        "speed": pygame.Vector2(random.uniform(0.5, 1.5), 0).rotate(random.randint(0, 359)),
        # How big the rock is - this is its radius, in pixels.
        "size": size,
    }
    return rock
```

When you use the function, you tell it **where** the rock goes, and how **big** it is. Then it gives you back a new rock.

* `random.randint(0, 359)` picks a random whole number from **0** to **359**, just like the **pick random** block in Scratch. That's the direction the rock goes in.
* `random.uniform(0.5, 1.5)` picks a random number from **0.5** to **1.5**, which can have a decimal point in it. That's how fast the rock goes.

Now let's make the first rock. We'll keep all of the rocks in a list, just like the bullets. Add this to the setup part, underneath `bullets = []`:

```python
# All of the rocks. To start with, there's one big rock, on the left-hand edge.
rocks = []
rocks.append(make_rock(pygame.Vector2(0, HEIGHT / 2), 40))
```

Next, add this to the update part, underneath the code that moves the bullets:

```python
    # Move the rocks.
    for rock in rocks:
        rock["position"] = rock["position"] + rock["speed"]
        wrap_around(rock["position"])
```

And last of all, add this to the drawing part, *above* the code that draws the bullets:

```python
    # Draw every rock, as a circle outline 2 pixels thick.
    for rock in rocks:
        pygame.draw.circle(screen, ROCK_COLOUR, rock["position"], rock["size"], 2)
```

The extra **2** at the end tells pygame to only draw the *outline* of the circle, **2** pixels thick, instead of filling it in.

Run the game a few times. Each time, the rock should drift off in a different direction. You can't shoot it yet, though - the bullets go straight through!

* *Can you add a second rock?*

---

</section>
<section markdown="1">

## 🎯 Step 8: Shoot the asteroid

Each time round the game loop, we need to check every bullet against every rock, to see if any of them have hit each other. That's a **for** loop inside another **for** loop!

Add this to the update part, underneath the code that moves the rocks:

```python
    # Has a bullet hit a rock?
    for bullet in bullets[:]:
        for rock in rocks[:]:
            if bullet["position"].distance_to(rock["position"]) < rock["size"]:
                # Get rid of the bullet and the rock.
                bullets.remove(bullet)
                rocks.remove(rock)

                # This bullet's gone now, so stop checking it against rocks.
                break
```

How do we know if a bullet has hit a rock? `distance_to` works out how far it is from the bullet to the middle of the rock. The rock's **size** is its radius - the distance from its middle to its edge. So if the bullet is *closer* to the middle than that, it must be inside the rock!

When a bullet hits a rock, we take both of them out of their lists. Then `break` jumps straight out of the inner **for** loop. The bullet has gone, so there's no point checking it against any more rocks - and if we tried to take it out of the list a second time, Python would stop with an error.

Run the game, and shoot the rock!

<details markdown="1">
<summary>🤓 Try this: what goes wrong without the <code>[:]</code>?</summary>

In Step 6, we said Python gets muddled if you take things out of a list while you're going through it. You can see this for yourself. Type this into the **Shell** part of Thonny (press **Enter** after each line, and twice after the **for** loop):

```python
numbers = [1, 2, 3, 4]
for n in numbers:
    numbers.remove(n)
print(numbers)
```

You'd expect the list to be empty, because we took every number out... but it says **[2, 4]**! What happened?

While a **for** loop goes through a list, it keeps count of where it's got to: the first thing in the list, then the second, then the third. When we take out **1**, everything else shuffles along one place, so **2** is now first. But the loop has already done the first thing, so next it does the *second* thing - which is now **3**. Poor old **2** gets skipped!

Now try it again with `for n in numbers[:]:` instead. This time, the loop goes through a *copy* of the list, which doesn't change, so nothing gets skipped, and the list ends up empty.

In our game, if a bullet hits a rock and gets taken out of the list, the next bullet would be skipped - so it could fly straight through a rock without hitting it! That's why we go through `bullets[:]`.

Going through `rocks[:]` is just to be safe. We `break` straight after taking a rock out, so the loop never gets the chance to skip one. But it's a good habit: whenever you take things out of a list inside a **for** loop, go through a copy.

</details>

---

</section>
<section markdown="1">

## ✂️ Step 9: Split the asteroids

In Asteroids, big rocks don't just disappear - they split into two smaller rocks, and those split into even smaller rocks. Only the smallest rocks disappear when you hit them.

Our big rocks have a size of **40**. When one gets hit, we'll make two new rocks with a size of **20**, in the same place. When one of *those* gets hit, we'll make two rocks with a size of **10**. And when one of those gets hit, it just disappears.

Change the code from the last step, adding the new lines in the middle, so that it looks like this:

```python
    # Has a bullet hit a rock?
    for bullet in bullets[:]:
        for rock in rocks[:]:
            if bullet["position"].distance_to(rock["position"]) < rock["size"]:
                # Get rid of the bullet and the rock.
                bullets.remove(bullet)
                rocks.remove(rock)

                # If the rock was big enough, split it into two smaller ones.
                if rock["size"] > 10:
                    rocks.append(make_rock(rock["position"], rock["size"] / 2))
                    rocks.append(make_rock(rock["position"], rock["size"] / 2))

                # This bullet's gone now, so stop checking it against rocks.
                break
```

`rock["size"] / 2` is half the size of the rock that got hit. The `make_rock` function gives each new rock its own random direction, so the two pieces fly off different ways.

Remember the comment in `make_rock` about making a *copy* of the position? This is why! Both of the new rocks start in the same place. If they shared the same Vector2, moving one of them would move the other one too, and they'd stick together forever.

Run the game, and blast the rock into tiny pieces!

* *How many times do you have to hit one big rock to get rid of it completely?*
* *What happens if you change **10** to **5**?*

---

</section>
<section markdown="1">

## 🏆 Step 10: Clear the screen to reach the next level

The aim of the game is to clear all of the rocks off the screen. When you do, you go up a level. Level 1 starts with **1** rock, level 2 starts with **2** rocks, and so on.

First, we need a function that makes as many big rocks as we ask for. Add this underneath the `make_rock` function:

```python
def make_rocks(how_many):
    rocks = []
    for i in range(how_many):
        # Start each big rock somewhere along the left-hand edge.
        position = pygame.Vector2(0, random.randint(0, HEIGHT))
        rocks.append(make_rock(position, 40))
    return rocks
```

`range(how_many)` counts from **0** up to (but not including) `how_many`, so the code inside the **for** loop runs `how_many` times. We don't actually use the number `i` - we just want to make a rock each time round.

We also want to write messages on the screen, like "Level 2". Add this function underneath `make_rocks`:

```python
def show_message(text):
    # Write a message in the middle of the window, and wait for 2 seconds.
    message = font.render(text, True, SHIP_COLOUR)
    screen.blit(message, message.get_rect(center=screen.get_rect().center))
    pygame.display.flip()
    pygame.time.wait(2000)
```

* `font.render(...)` turns some words into a picture.
* `screen.blit(...)` draws the picture in the middle of the window, and `pygame.display.flip()` shows it on the screen.
* `pygame.time.wait(2000)` waits for **2000** milliseconds, which is **2** seconds.

To write on the screen, we need a **font**. Now find the code in the setup part that makes the first rock:

```python
# All of the rocks. To start with, there's one big rock, on the left-hand edge.
rocks = []
rocks.append(make_rock(pygame.Vector2(0, HEIGHT / 2), 40))
```

and change it to this:

```python
# Fonts, for writing on the screen. The number is how big the letters are.
font = pygame.font.Font(None, 64)
small_font = pygame.font.Font(None, 32)

# Level 1 starts with 1 rock, level 2 with 2 rocks, and so on.
level = 1
rocks = make_rocks(level)
```

Next, add this to the update part, underneath the code that checks whether a bullet has hit a rock (make sure it's lined up with the `for` at the start of that code, not inside it):

```python
    # Have all of the rocks gone?
    if len(rocks) == 0:
        level = level + 1
        show_message("Level " + str(level))

        # Put the ship back in the middle, and start the next level.
        ship_position = pygame.Vector2(CENTRE)
        ship_speed = pygame.Vector2(0, 0)
        ship_angle = 270
        rocks = make_rocks(level)
```

* `len(rocks)` tells us how many things there are in the `rocks` list. When it's **0**, there are no rocks left!
* `str(level)` turns the level number into words, so that we can stick it on the end of "Level ".
* We put the ship back in the middle, because the new rocks start on the left-hand edge. If the ship was over there, it would be a bit unfair!

Finally, let's show the level all of the time. Add this to the drawing part, underneath `draw_ship()`:

```python
    # Show which level you're on, in the top-left corner.
    level_text = small_font.render("Level " + str(level), True, SHIP_COLOUR)
    screen.blit(level_text, (10, 10))
```

Run the game, and clear the screen. Can you get to level 3?

* *Can you make the game start at level 5? Hint: you only need to change one number.*

---

</section>
<section markdown="1">

## 💀 Step 11: Don't crash!

At the moment, the ship can fly straight through the rocks. That's far too easy! If the ship hits a rock, it should crash, and you have to start the level again.

We can check this in the same way as the bullets: if the middle of the ship is close enough to the middle of a rock, they must be touching. The ship is about **10** pixels from its middle to its edge, so we'll add that on to the rock's size.

Add this to the end of the update part, underneath the code you added in the last step:

```python
    # Has the ship crashed into a rock?
    for rock in rocks:
        if ship_position.distance_to(rock["position"]) < rock["size"] + 10:
            show_message("Crashed!")

            # Put the ship back in the middle, and start the level again.
            ship_position = pygame.Vector2(CENTRE)
            ship_speed = pygame.Vector2(0, 0)
            ship_angle = 270
            rocks = make_rocks(level)
            break
```

After a crash, there's a brand new set of rocks, so `break` stops checking the old ones.

Now try flying into a rock. Crash! Can you clear the screen without crashing?

* *What happens if you change **10** to **0**, or to **30**? Which is the fairest?*

---

</section>
<section markdown="1">

## 🤔 Challenges

* *Can you give the player 3 lives, and show "Game over" when they've all gone? Hint: instead of starting the level again when you crash, just put the ship back in the middle.*
* *Can you add a score? Small rocks are hardest to hit, so they could be worth the most points.*
* *Can you make the small rocks go faster than the big ones? Hint: look at `random.uniform` in `make_rock`.*
* *Can you draw a flame coming out of the back of the ship while the engine is firing? Hint: look at how `draw_ship` works out where the corners go.*
* *Can you make the rocks look rocky and lumpy, instead of round? Hint: `pygame.draw.polygon` draws a shape from a list of corners, just like the ship.*
* *Can you play a sound when a rock gets hit? Look up `pygame.mixer.Sound` to find out how.*
* *What else can you think of?*

</section>
