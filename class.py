class Sensor: # Python convention is to capitalize class names
    sensor_count = 0 # FIX 1: Removed the comma, making it an integer

    def __init__(self, sensor_id, location, reading_type):
        self.sensor_id = sensor_id
        self.location = location
        self.reading_type = reading_type
        self.is_active = True
        self.total_readings_taken = 0 # Correctly initialized
        Sensor.sensor_count += 1 # Increment class attribute using ClassName.attribute

    def take_reading(self, value): # Expects a single value argument
        if not self.is_active: # More Pythonic way to check boolean False
            # FIX 2: Use self.sensor_id for instance attribute
            print(f"Sensor {self.sensor_id} at {self.location} is inactive. Can't take readings.")
            return None
        else:
            print(f"Sensor {self.sensor_id} at {self.location} reports {value} {self.reading_type}.")
            self.total_readings_taken += 1 # FIX 3: Corrected attribute name
            return {"id": self.sensor_id, "type": self.reading_type, "value": value}

    def deactivate(self):
        self.is_active = False
        print(f"Sensor {self.sensor_id} has been deactivated.")

    def activate(self):
        self.is_active = True
        print(f"Sensor {self.sensor_id} has been activated.")

    def __str__(self):
        current_state = (
            f"Sensor ID: {self.sensor_id} | "
            f"Type: {self.reading_type} | "
            f"Location: {self.location} | "
            f"Active: {self.is_active} | "
            f"Readings Taken: {self.total_readings_taken}"
        )
        return current_state # FIX 4: Must return the string

# --- Testing the Sensor class ---

temp_sensor = Sensor("TEMP-001", "Server Room", "Temperature")
humid_sensor = Sensor("HUMID-A05", "Lab 1", "Humidity")

# FIX 7: Print the total sensor count
print(f"Total sensors created: {Sensor.sensor_count}")

print("\n--- Testing Temperature Sensor ---")
# FIX 5: Call take_reading multiple times, once for each value
temp_sensor.take_reading(25.5)
temp_sensor.take_reading(26.1)
temp_sensor.take_reading(24.9)

print("\n--- Testing Humidity Sensor Deactivation/Activation ---")
humid_sensor.deactivate()
humid_sensor.take_reading(60.3) # This should print "inactive" message
humid_sensor.activate()
humid_sensor.take_reading(61.5) # This should print the reading

# FIX 6: Print objects directly to use the __str__ method
print("\n--- Current Sensor States ---")
print(temp_sensor)
print(humid_sensor)

# You can also get the dictionary from take_reading and print it:
# result_dict = temp_sensor.take_reading(25.0)
# if result_dict:
#     print(f"Received reading dict: {result_dict}")