import plasma
#from plasma import plasma_stick
from random import uniform
import machine
import time
    
# Set how many LEDs you have
NUM_LEDS = 50

# How much snow? [bigger number = more snowflakes]
SNOW_INTENSITY = 0.0002

# Change RGB colours here (RGB colour picker: https://g.co/kgs/k2Egjk )
BACKGROUND_COLOUR = [30, 50, 50]  # dim blue
SNOW_COLOUR = [240, 255, 255]  # bluish white

# How many sparkles? [bigger number = more sparkles]
SPARKLE_INTENSITY = 0.005

# Change your colours here! RGB colour picker: https://g.co/kgs/k2Egjk
SPARKLE_COLOUR = [255, 255, 0]

# how quickly current colour changes to target colour [1 - 255]
FADE_UP_SPEED = 255  # abrupt change for a snowflake
FADE_DOWN_SPEED = 1

# Pick two hues from the colour wheel (from 0-360°, try https://www.cssscript.com/demo/hsv-hsl-color-wheel-picker-reinvented/ )
HUE_1 = 40
HUE_2 = 285

# Set up brightness (between 0 and 1)
BRIGHTNESS = 0.5

# Set up speed (wait time between colour changes, in seconds)
SPEED = 1

offset = 0.0

count = 1

def display_current():
    # paint our current LED colours to the strip
    for i in range(NUM_LEDS):
        led_strip.set_rgb(i, current_leds[i][0], current_leds[i][1], current_leds[i][2])


def move_to_target():
    # nudge our current colours closer to the target colours
    for i in range(NUM_LEDS):
        for c in range(3):  # 3 times, for R, G & B channels
            if current_leds[i][c] < target_leds[i][c]:
                current_leds[i][c] = min(current_leds[i][c] + FADE_UP_SPEED, target_leds[i][c])  # increase current, up to a maximum of target
            elif current_leds[i][c] > target_leds[i][c]:
                current_leds[i][c] = max(current_leds[i][c] - FADE_DOWN_SPEED, target_leds[i][c])  # reduce current, down to a minimum of target


# Create a list of [r, g, b] values that will hold current LED colours, for display
current_leds = [[0] * 3 for i in range(NUM_LEDS)]
# Create a list of [r, g, b] values that will hold target LED colours, to move towards
target_leds = [[0] * 3 for i in range(NUM_LEDS)]

# set up the WS2812 / NeoPixel™ LEDs
led_strip = plasma.WS2812(NUM_LEDS, 0, 0)

# start updating the LED strip
led_strip.start()

# Setup for the button pins
user_button = machine.Pin(22, machine.Pin.IN)
a_button = machine.Pin(12, machine.Pin.IN, machine.Pin.PULL_UP)

def button_pressed(self):
    a_button.irq(handler=None)    
    print("A Button pressed!")
    global count    
    count += 1
    if count > 4:
        count = 1
    print("Effect", count)
    
def user_button_pressed(self):
    user_button.irq(handler=None)    
    print("Boot Button pressed!")
    global count    
    count -= 1
    if count < 1:
        count = 4
    print("Effect", count)

# Effects
while True:
    while count == 1:
        # Snow effect
        FADE_UP_SPEED = 255  # abrupt change for a snowflake
        FADE_DOWN_SPEED = 1
        BACKGROUND_COLOUR = [30, 50, 50]  # dim blue
        SNOW_COLOUR = [240, 255, 255]  # bluish white
        for i in range(NUM_LEDS):
            # randomly add snow
            if SNOW_INTENSITY > uniform(0, 1):
                # set a target to start a snowflake
                target_leds[i] = SNOW_COLOUR
            # slowly reset snowflake to background
            if current_leds[i] == target_leds[i]:
                target_leds[i] = BACKGROUND_COLOUR
        move_to_target()   # nudge our current colours closer to the target colours
        display_current()  # display current colours to strip
        a_button.irq(trigger=machine.Pin.IRQ_FALLING,handler=button_pressed)
        user_button.irq(trigger=machine.Pin.IRQ_FALLING,handler=user_button_pressed)

    while count == 2:
        #Sparkles effect
        FADE_UP_SPEED = 2
        FADE_DOWN_SPEED = 2
        BACKGROUND_COLOUR = [50, 50, 0]
        for i in range(NUM_LEDS):
            # randomly add sparkles
            if SPARKLE_INTENSITY > uniform(0, 1):
                # set a target to start a sparkle
                target_leds[i] = SPARKLE_COLOUR
            # for any sparkles that have achieved max sparkliness, reset them to background
            if current_leds[i] == target_leds[i]:
                target_leds[i] = BACKGROUND_COLOUR
        move_to_target()   # nudge our current colours closer to the target colours
        display_current()  # display current colours to strip
        a_button.irq(trigger=machine.Pin.IRQ_FALLING,handler=button_pressed)
        user_button.irq(trigger=machine.Pin.IRQ_FALLING,handler=user_button_pressed)

    while count == 3:
        # Alternative Blinkies effect
        for i in range(NUM_LEDS):
            # the if statements below use a modulo operation to identify the even and odd numbered LEDs
            if (i % 2) == 0:
                led_strip.set_hsv(i, HUE_1 / 360, 1.0, BRIGHTNESS)
            else:
                led_strip.set_hsv(i, HUE_2 / 360, 1.0, BRIGHTNESS)
        time.sleep(SPEED)

        for i in range(NUM_LEDS):
            if (i % 2) == 0:
                led_strip.set_hsv(i, HUE_2 / 360, 1.0, BRIGHTNESS)
            else:
                led_strip.set_hsv(i, HUE_1 / 360, 1.0, BRIGHTNESS)
        time.sleep(SPEED)
        a_button.irq(trigger=machine.Pin.IRQ_FALLING,handler=button_pressed)
        user_button.irq(trigger=machine.Pin.IRQ_FALLING,handler=user_button_pressed)

    while count == 4:
        # Colour cycle effect
        offset += float(10) / 2000.0

        for i in range(NUM_LEDS):
            hue = float(i) / NUM_LEDS
            led_strip.set_hsv(i, offset, 1.0, 0.5)

        time.sleep(1.0 / 60)
        a_button.irq(trigger=machine.Pin.IRQ_FALLING,handler=button_pressed)
        user_button.irq(trigger=machine.Pin.IRQ_FALLING,handler=user_button_pressed)