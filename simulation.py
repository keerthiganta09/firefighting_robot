"""Laptop-friendly simulation; no Raspberry Pi hardware or extra packages required."""

class RobotSimulation:
    def __init__(self):
        self.flame_detected = False
        self.distance_cm = 60.0
        self.temperature_c = 29.0

    def read_flame_sensor(self):
        return self.flame_detected

    def read_distance(self):
        return self.distance_cm

    def read_temperature(self):
        return self.temperature_c

    def set_fire_scenario(self):
        """Simulate a detected flame and a nearby target."""
        self.flame_detected = True
        self.distance_cm = 35.0
        self.temperature_c = 48.0

    def set_obstacle_scenario(self):
        self.flame_detected = False
        self.distance_cm = 12.0
        self.temperature_c = 30.0

    def reset(self):
        self.flame_detected = False
        self.distance_cm = 60.0
        self.temperature_c = 29.0
