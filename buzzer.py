"""Simple active-buzzer control."""

class Buzzer:
    def __init__(self, pin=None, simulated=False, active_high=True):
        self.simulated = simulated
        self.active_high = active_high
        if not simulated:
            from machine import Pin
            if pin is None:
                raise ValueError("Buzzer GPIO pin is required.")
            self.pin = Pin(pin, Pin.OUT)
            self.off()

    def on(self):
        if self.simulated:
            print("[SIM] Buzzer ON")
        else:
            self.pin.value(1 if self.active_high else 0)

    def off(self):
        if self.simulated:
            print("[SIM] Buzzer OFF")
        else:
            self.pin.value(0 if self.active_high else 1)
