"""Servo positioning using 50 Hz PWM."""

class ServoController:
    def __init__(self, pin=None, simulated=False):
        self.simulated = simulated
        if not simulated:
            from machine import Pin, PWM
            if pin is None:
                raise ValueError("Servo GPIO pin is required.")
            self.pwm = PWM(Pin(pin))
            self.pwm.freq(50)

    def set_angle(self, angle):
        angle = max(0, min(180, int(angle)))
        if self.simulated:
            print("[SIM] Servo angle:", angle)
            return
        # Approximate pulse range; calibrate for your servo.
        pulse_us = 500 + (angle / 180) * 2000
        duty = int(pulse_us * 65535 / 20000)
        self.pwm.duty_u16(duty)

    def deinit(self):
        if not self.simulated:
            self.pwm.deinit()
