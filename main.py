"""
Fire Fighting Robot Car - Raspberry Pi Pico / MicroPython

Laptop demo:
    python main.py

Pico hardware:
    Set SIMULATION_MODE = False in config.py, verify wiring and run with
    MicroPython on the Pico. Hardware mode is not tested in this repository.
"""
import time
import config

from simulation import RobotSimulation
from flame_sensor import FlameSensor
from ultrasonic_sensor import UltrasonicSensor
from temperature_sensor import TemperatureSensor
from motor_control import MotorController
from servo_control import ServoController
from water_pump import WaterPump
from buzzer import Buzzer


def build_robot():
    simulated = config.SIMULATION_MODE
    simulator = RobotSimulation() if simulated else None

    flame = FlameSensor(config.FLAME_SENSOR_PIN, simulated=simulated, simulator=simulator)
    ultrasonic = UltrasonicSensor(
        config.ULTRASONIC_TRIG_PIN,
        config.ULTRASONIC_ECHO_PIN,
        simulated=simulated,
        simulator=simulator
    )
    temperature = TemperatureSensor(
        config.DHT22_PIN, simulated=simulated, simulator=simulator
    )
    motors = MotorController({
        "left_forward": config.MOTOR_LEFT_FORWARD,
        "left_backward": config.MOTOR_LEFT_BACKWARD,
        "right_forward": config.MOTOR_RIGHT_FORWARD,
        "right_backward": config.MOTOR_RIGHT_BACKWARD,
    }, simulated=simulated)
    servo = ServoController(config.SERVO_PIN, simulated=simulated)
    pump = WaterPump(config.PUMP_PIN, simulated=simulated)
    buzzer = Buzzer(config.BUZZER_PIN, simulated=simulated)

    return simulator, flame, ultrasonic, temperature, motors, servo, pump, buzzer


def run_demo():
    (simulator, flame, ultrasonic, temperature,
     motors, servo, pump, buzzer) = build_robot()

    print("\n=== FIRE FIGHTING ROBOT CAR: LAPTOP SIMULATION ===")
    print("Scenario 1: Normal environment")
    check_environment(flame, ultrasonic, temperature, motors, servo, pump, buzzer)
    time.sleep(1)

    print("\nScenario 2: Simulated fire detected")
    simulator.set_fire_scenario()
    check_environment(flame, ultrasonic, temperature, motors, servo, pump, buzzer)

    # This software demo only prints simulated actions.
    # A real pump should only run in a supervised, controlled test setup.
    pump.off()
    motors.stop()
    buzzer.off()
    print("\nSimulation completed. No physical hardware was operated.")


def check_environment(flame, ultrasonic, temperature, motors, servo, pump, buzzer):
    flame_found = flame.is_flame_detected()
    distance = ultrasonic.distance_cm()
    temp = temperature.read_celsius()

    print("Flame detected:", flame_found)
    print("Distance (cm):", distance)
    print("Temperature (C):", temp)

    if distance is not None and distance < config.SAFE_DISTANCE_CM:
        print("Obstacle nearby: stopping robot.")
        motors.stop()
    elif flame_found:
        print("Fire alert: stopping movement and activating alert.")
        motors.stop()
        buzzer.on()
        servo.set_angle(config.SERVO_CENTER_DEGREES)
        if temp >= config.FIRE_TEMPERATURE_LIMIT_C:
            print("Temperature threshold reached in simulation.")
        print("Simulated water response:")
        pump.on()
        time.sleep(1)
        pump.off()
        buzzer.off()
    else:
        print("No fire detected: robot can move forward.")
        motors.forward()


if __name__ == "__main__":
    if config.SIMULATION_MODE:
        run_demo()
    else:
        print("Hardware mode selected. Use a supervised test and verified wiring.")
        print("A continuous hardware-control loop is intentionally not started by default.")
