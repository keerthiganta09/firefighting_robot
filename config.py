"""
Hardware configuration for Raspberry Pi Pico / Pico W.
IMPORTANT: GPIO numbers below are EXAMPLE assignments only.
Confirm your actual wiring and module voltage requirements before hardware use.
"""
SIMULATION_MODE = True

# Example GPIO assignments (BCM-style Pico GP numbers)
FLAME_SENSOR_PIN = 16       # Digital output from flame sensor module
ULTRASONIC_TRIG_PIN = 17
ULTRASONIC_ECHO_PIN = 18    # Use a voltage divider/level shifter if module outputs 5V
DHT22_PIN = 15

# Example L298N motor-driver input pins
MOTOR_LEFT_FORWARD = 2
MOTOR_LEFT_BACKWARD = 3
MOTOR_RIGHT_FORWARD = 4
MOTOR_RIGHT_BACKWARD = 5

SERVO_PIN = 6
PUMP_PIN = 7                # Control a suitable transistor/MOSFET/relay driver, never the pump directly
BUZZER_PIN = 8

SAFE_DISTANCE_CM = 20
FIRE_TEMPERATURE_LIMIT_C = 45
SERVO_CENTER_DEGREES = 90
SERVO_LEFT_DEGREES = 45
SERVO_RIGHT_DEGREES = 135
