# The script of the game goes in this file.

label start:

    scene bg_bedroom with dissolve

    show eileen base with dissolve
    eileen "What's your name?"
    show shadowbuoyy base at left with moveinleft

    menu:
        "My name is Shadowbuoyy.":
            eileen "That's what I thought!"

        "My name is David.":
            eileen "I'm sorry, I thought you were Shadowbuoyy."

        "Say nothing.":
            jump say_nothing

    
    shadowbuoyy "What's your name?"

    eileen "My name is Eileen."

 

    # This ends the game.

    return

label say_nothing:
    eileen "I must be going..."
    return