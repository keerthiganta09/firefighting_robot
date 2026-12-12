"""Flame sensor abstraction for Raspberry Pi Pico MicroPython."""

class FlameSensor:
    def __init__(self, pin=None, active_low=True, simulated=False, simulator=None):
        self.simulated = simulated
        self.simulator = simulator
        self.active_low = active_low
        if not simulated:
            from machine import Pin
            if pin is None:
                raise ValueError("A GPIO pin is required in hardware mode.")
            self.pin = Pin(pin, Pin.IN)

    def is_flame_detected(self):
        if self.simulated:
            return self.simulator.read_flame_sensor()
        raw = self.pin.value()
        return raw == 0 if self.active_low else raw == 1
