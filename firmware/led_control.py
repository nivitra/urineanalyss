class LEDControl:
    def __init__(self, pin=18):
        self.pin = pin
        print(f"Initialized LED control on GPIO {self.pin}")

    def set_brightness(self, level):
        print(f"Setting LED brightness to {level}%")

    def turn_on(self):
        self.set_brightness(100)

    def turn_off(self):
        self.set_brightness(0)

if __name__ == "__main__":
    led = LEDControl()
    led.turn_on()
    led.turn_off()
