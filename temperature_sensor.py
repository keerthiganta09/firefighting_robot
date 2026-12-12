"""DHT22 temperature sensor abstraction for Raspberry Pi Pico."""

class TemperatureSensor:
    def __init__(self, pin=None, simulated=False, simulator=None):
        self.simulated = simulated
        self.simulator = simulator
        if not simulated:
            from machine import Pin
            import dht
            if pin is None:
                raise ValueError("A GPIO pin is required.")
            self.sensor = dht.DHT22(Pin(pin))

    def read_celsius(self):
        if self.simulated:
            return float(self.simulator.read_temperature())
        self.sensor.measure()
        return float(self.sensor.temperature())
