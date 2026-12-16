# import SenseHAT simulator
from sense_emu import SenseHat

sense_hat = SenseHat () # assign an instance/object of the SenseHat class to sense_hat
temp = sense_hat.get_temperature() # use method named "get_temperature()" on the sense_hat object, then the result stored in "temp"
humidity = sense_hat.get_humidity()
press = sense_hat.get_pressure()
accel = sense_hat.get_accelerometer_raw()
gyroscope = sense_hat.get_gyroscope_raw()
print("Temperature: {:.2f} Deg.C".format(temp)) # print the data, the data should be formatted into string placeholders and displayed in two decimal places
print("Humidity: {:.2f}%".format(humidity))
print("Pressure: {:.2f} milibars".format(press))
print("Accelerometer Data: X={:.2f}, y={2:.f}, Z={:.2f}".format(accel['x'], accel['y'], accel['z']))
print("Gyroscope Data: X={:.2f}, y={:.2f}, Z={:.2f}".format(gyroscope['x'], gyroscope['y'], gyroscope['z']))
