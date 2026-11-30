import rev
import ports
from ultime.autoproperty import autoproperty
from ultime.subsystem import Subsystem
from ultime.switch import Switch


class Claw(Subsystem):
    speed_motor = autoproperty(0.1)

    def __init__(self):
        super().__init__()

        self._motor = rev.SparkMax(
            ports.CAN.claw_motor, rev.SparkMax.MotorType.kBrushless
        )
        self.switch = Switch(
            Switch.Type.NormallyOpen,
            ports.DIO.claw_switch_min,
        )

    def grab(self):
        self._motor.set(self.speed_motor)



    def ungrab(self):
        self._motor.set(-self.speed_motor)


    def stop(self):
        self._motor.stopMotor()

    def is_open(self) -> bool:
        return self.switch.isPressed()

