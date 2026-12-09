import rev
import wpilib

import ports
from ultime.autoproperty import autoproperty
from ultime.subsystem import Subsystem


class Slider(Subsystem):
    speed = autoproperty(0.3)

    def __init__(self):
        super().__init__()
        self._motor = wpilib.VictorSP(ports.PWM.slider_motor)

    def slide_right(self):
        self._motor.set(self.speed)

    def slide_left(self):
        self._motor.set(-self.speed)

    def stop(self):
        self._motor.stopMotor()

    def logValues(self):
        super().logValues()
        self.log("motor_output", self._motor.get())
