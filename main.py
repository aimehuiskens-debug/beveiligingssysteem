verkeer = 0
parkingVrij = 0
modus = 0

def on_button_pressed_a():
    global verkeer, parkingVrij, modus
    basic.show_string("CITY")
    TPBot.set_travel_speed(40, 40)
    while True:
        # simulatie van stadssensoren
        verkeer = Math.random_range(0, 10)
        parkingVrij = Math.random_range(0, 3)
        # -----------------------
        # NOODMODUS (hoogste prioriteit)
        # -----------------------
        # -----------------------
        # PARKEERBEGELEIDING
        # -----------------------
        # -----------------------
        # DRUK VERKEER
        # -----------------------
        # -----------------------
        # NORMALE MODUS
        # -----------------------
        if verkeer > 8:
            modus = 3
            TPBot.stop_car()
            basic.show_string("NOOD")
            music.play_tone(196, music.beat(BeatFraction.WHOLE))
        elif parkingVrij > 0:
            modus = 2
            basic.show_string("PARK")
            TPBot.set_wheels(40, 40)
            basic.pause(600)
            TPBot.stop_car()
        elif verkeer > 4:
            modus = 1
            basic.show_string("DRUK")
            TPBot.stop_car()
            basic.pause(800)
        else:
            modus = 0
            basic.show_icon(IconNames.HAPPY)
            TPBot.set_wheels(40, 40)
            basic.pause(500)
        basic.pause(200)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_forever():
    pass
basic.forever(on_forever)
