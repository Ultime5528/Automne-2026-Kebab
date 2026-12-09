import rev
import ports
from ultime.autoproperty import autoproperty
from ultime.subsystem import Subsystem
from ultime.switch import Switch


class Claw(Subsystem):
    speed_motor_grab = autoproperty(0.2)
    speed_motor_ungrab = autoproperty(-0.05)
    def __init__(self):
        super().__init__()

        self._motor = rev.SparkMax(
            ports.CAN.claw_motor, rev.SparkMax.MotorType.kBrushless
        )

    def grab(self):
        self._motor.set(self.speed_motor_grab)

    def ungrab(self):
        self._motor.set(self.speed_motor_ungrab)

    def stop(self):
        self._motor.stopMotor()

    def logValues(self):
        super().logValues()
        self.log("motor_output", self._motor.get())
