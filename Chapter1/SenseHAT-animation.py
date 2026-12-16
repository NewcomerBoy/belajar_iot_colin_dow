from sense_emu import SenseHat
import time
sense_hat = SenseHat ()
R = [255, 0, 0] # Red
O = [255, 165, 0] # Orange
Y = [255, 255, 0] # Yellow
B = [0, 0, 0] # Black
frame1 = [
B, B, B, B, B, B, B, B,
B, B, B, B, B, B, B, B,
B, B, B, R, R, B, B, B,
B, B, R, R, R, R, B, B,
B, B, R, R, R, R, B, B,
B, B, B, R, R, B, B, B,
B, B, B, B, B, B, B, B,
B, B, B, B, B, B, B, B
] 
frame2 = [
B, B, Y, O, O, Y, B, B,
B, Y, O, R, R, O, Y, B,
Y, O, R, Y, Y, R, O, Y,
O, R, Y, B, B, Y, R, O,
O, R, Y, B, B, Y, R, O,
Y, O, R, Y, Y, R, O, Y,
B, Y, O, R, R, O, Y, B,
B, B, Y, O, O, Y, B, B
] 
frame3 = [
O, R, R, Y, Y, R, R, O,
R, Y, O, O, O, O, Y, R,
Y, O, B, B, B, B, O, Y,
O, B, B, B, B, B, B, O,
O, B, B, B, B, B, B, O,
Y, O, B, B, B, B, O, Y,
R, Y, O, O, O, O, Y, R,
O, R, R, Y, Y, R, R, O
] 
frames = [frame1, frame2, frame3]

while True:
  for frame in frames:
    sense_hat.set_pixels(frame)
    time_sleep(0.5)
  sense_hat.clear()
  time.sleep(0.2)
