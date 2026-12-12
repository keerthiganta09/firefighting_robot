"""HC-SR04-style ultrasonic sensor abstraction for Pico."""

class UltrasonicSensor:
    def __init__(self, trig_pin=None, echo_pin=None, simulated=False, simulator=None):
        self.simulated = simulated
        self.simulator = simulator
        if not simulated:
            from machine import Pin
            if trig_pin is None or echo_pin is None:
                raise ValueError("TRIG and ECHO GPIO pins are required.")
            self.trig = Pin(trig_pin, Pin.OUT)
            self.echo = Pin(echo_pin, Pin.IN)

    def distance_cm(self):
        if self.simulated:
            return float(self.simulator.read_distance())

        import machine, time
        self.trig.low()
        time.sleep_us(2)
        self.trig.high()
        time.sleep_us(10)
        self.trig.low()

        # Avoid hanging forever if no echo is received.
        start = time.ticks_us()
        timeout_us = 30000
        while self.echo.value() == 0:
            if time.ticks_diff(time.ticks_us(), start) > timeout_us:
                return None
        pulse_start = time.ticks_us()

        while self.echo.value() == 1:
            if time.ticks_diff(time.ticks_us(), pulse_start) > timeout_us:
                return None
        pulse_end = time.ticks_us()

        pulse_duration = time.ticks_diff(pulse_end, pulse_start)
        return (pulse_duration * 0.0343) / 2
