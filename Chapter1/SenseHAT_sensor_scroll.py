from sense_emu import SenseHat
import time
sense_hat = SenseHat()
speed = 0.05 # set the scrollling speed
sense_hat.set_rotation(270) # adjust the orientation of the Sense HAT's LED matrix so that it matches the orientation of the Raspberry Pi
red = [255, 0, 0]
green = [0, 255, 0]

while True:
  sense_hat.show_message ("Temperature: %.1fC, " %sense_hat.get_temperature(), scroll_speed=speed, text_colour=green)
  sense_hat.show_message ("Humidity: %.1f%%, " %sense_hat.get_humidity(), scroll_speed=speed, text_colour=green)
  sense_hat.show_message ("Pressure: %.1fhPa" %sense_hat.get_pressure(), scroll_speed=speed, text_colour=red)
  time.sleep(1)
