"""Water-pump driver control. Never connect a pump directly to a Pico GPIO."""

class WaterPump:
    def __init__(self, pin=None, simulated=False, active_high=True):
        self.simulated = simulated
        self.active_high = active_high
        self.running = False
        if not simulated:
            from machine import Pin
            if pin is None:
                raise ValueError("Pump-driver GPIO pin is required.")
            self.pin = Pin(pin, Pin.OUT)
            self.off()

    def on(self):
        self.running = True
        if self.simulated:
            print("[SIM] Water pump ON")
        else:
            self.pin.value(1 if self.active_high else 0)

    def off(self):
        self.running = False
        if self.simulated:
            print("[SIM] Water pump OFF")
        else:
            self.pin.value(0 if self.active_high else 1)
