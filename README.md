# Fire Fighting Robot Car

A Python/MicroPython project concept for a four-wheel fire-fighting robot car built around a Raspberry Pi Pico (RP2040).

## Components

- Raspberry Pi Pico / Pico W
- Flame sensor module (digital output)
- DHT22 temperature and humidity sensor
- Ultrasonic distance sensor (HC-SR04-style)
- Motor driver (for example, L298N) and four DC motors
- Servo motor with a water nozzle
- Water pump with a suitable driver/relay module
- Active buzzer
- Suitable external power supply and common ground where required

## Features

- Flame detection
- Temperature monitoring
- Obstacle-distance checking
- Differential-drive motor commands
- Servo nozzle positioning
- Water-pump and buzzer control
- Laptop simulation without physical hardware

## Run the simulation on Windows

1. Install Python 3 if it is not already installed.
2. Open this folder in VS Code.
3. Open Terminal (`Ctrl + ``).
4. Run:

```bash
python main.py
```

The default `SIMULATION_MODE = True` setting uses simulated sensor values. It does not require a Pico or external packages.

## Hardware status

The laptop simulation is provided for development and demonstration. The hardware mode is a starting point and has **not** been tested on a physical robot. Before changing `SIMULATION_MODE` to `False`, identify the exact Pico board, sensor modules, motor driver, pump driver, servo, power supplies and wiring. Confirm every GPIO assignment against the actual circuit.

## Important electrical and safety notes

- Raspberry Pi Pico GPIO is 3.3V logic and is not 5V tolerant.
- Do not connect DC motors or a water pump directly to Pico GPIO pins. Use correctly rated motor and pump driver circuits.
- Many HC-SR04 modules output 5V on ECHO. Use a suitable voltage divider or level shifter before connecting to a Pico GPIO.
- Check the flame sensor's output voltage and logic polarity before connection.
- Power motors, pump and servo from suitable supplies; do not draw their operating current from a Pico GPIO.
- Use a common ground where the driver circuit requires it.
- Keep water away from the Pico, wiring, battery and other electronics. Use only a supervised, small, controlled demonstration; never use this robot to approach a real fire or electrical fire.

## Project files

| File | Purpose |
|---|---|
| `main.py` | Main demo and robot decision logic |
| `config.py` | Example GPIO assignments and thresholds |
| `simulation.py` | Simulated sensor environment |
| `flame_sensor.py` | Flame sensor interface |
| `ultrasonic_sensor.py` | Distance sensor interface |
| `temperature_sensor.py` | DHT22 interface |
| `motor_control.py` | DC motor driver commands |
| `servo_control.py` | Servo positioning |
| `water_pump.py` | Pump-driver control |
| `buzzer.py` | Buzzer control |

## Future improvements

- Add calibrated flame direction detection using multiple flame sensors.
- Add a safe scanning routine for the servo nozzle.
- Add a manual stop and fault-handling mechanism.
- Validate sensor readings and motor behavior on the actual hardware.
