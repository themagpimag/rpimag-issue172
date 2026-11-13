import time, plasma
from random import randrange, uniform

# Set number of LEDs
NUM_LEDS = 50

# Pick rnage of colour wheel to use
HUE_START = 20
HUE_END = 260

# Set brightness min & max (0.0 to 1.0)
BRIGHTNESS_MIN = 0.2
BRIGHTNESS_MAX = 0.4

# Set wait time between updates
SPEED = 0.1

# Pick *one* LED type by uncommenting the relevant line below:
# APA102 / DotStar™ LEDs
# led_strip = plasma.APA102(NUM_LEDS)
# WS2812 / NeoPixel™ LEDs
led_strip = plasma.WS2812(NUM_LEDS)


# Start updating the LED strip
led_strip.start()

# Light up all LEDs random colours and brightnesses
for i in range(NUM_LEDS-1):
    led_strip.set_hsv(i, randrange(HUE_START, HUE_END) / 360, 1.0, uniform(BRIGHTNESS_MIN, BRIGHTNESS_MAX))
# Set last LED to yellow
led_strip.set_hsv(NUM_LEDS-1, 280 / 360, 1.0, BRIGHTNESS_MAX)

# Comment out lines below for static lights
while True:
    # Update one random pixel at a time
    led_strip.set_hsv(randrange(0, NUM_LEDS-1), randrange(HUE_START, HUE_END) / 360, 1.0, uniform(BRIGHTNESS_MIN, BRIGHTNESS_MAX))
    # Twinkle the last LED in yellow
    if randrange(0, 100) < 40:
        led_strip.set_hsv(NUM_LEDS-1, 280 / 360, 1.0, uniform(0.4, 0.6))
    time.sleep(SPEED)