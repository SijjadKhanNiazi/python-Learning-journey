sensor_readings = [23.5,24.5,23.5,22.9,25.0,24.1]
unique_reading = set(sensor_readings)
unique_reading.add(26.2)
print(f"set = {unique_reading}")
unique_reading.add(25.0)
print(f"after duplication = {unique_reading}")
critical_temps = {25.0,26.0,27.0}
intersection_set = unique_reading & critical_temps
print(f"intersection of sets = {intersection_set}")
print(f"difference set is = {unique_reading - critical_temps}")
