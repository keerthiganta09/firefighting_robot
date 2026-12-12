"""Basic differential-drive motor control through a motor driver."""

class MotorController:
    def __init__(self, pins=None, simulated=False):
        self.simulated = simulated
        if not simulated:
            from machine import Pin
            if pins is None:
                raise ValueError("Motor pin mapping is required.")
            self.left_forward = Pin(pins["left_forward"], Pin.OUT)
            self.left_backward = Pin(pins["left_backward"], Pin.OUT)
            self.right_forward = Pin(pins["right_forward"], Pin.OUT)
            self.right_backward = Pin(pins["right_backward"], Pin.OUT)
            self.stop()

    def _set(self, lf, lb, rf, rb):
        if self.simulated:
            print("[SIM] Motor outputs:", lf, lb, rf, rb)
            return
        self.left_forward.value(lf)
        self.left_backward.value(lb)
        self.right_forward.value(rf)
        self.right_backward.value(rb)

    def forward(self):
        self._set(1, 0, 1, 0)

    def backward(self):
        self._set(0, 1, 0, 1)

    def turn_left(self):
        self._set(0, 1, 1, 0)

    def turn_right(self):
        self._set(1, 0, 0, 1)

    def stop(self):
        self._set(0, 0, 0, 0)
