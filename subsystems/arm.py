import rev

import ports
from ultime.autoproperty import autoproperty
from ultime.subsystem import Subsystem
from ultime.switch import Switch


class Arm(Subsystem):

    speed_motor = autoproperty(0.2)
    speed_maintain = autoproperty(0.05)

    def __init__(self):
        super().__init__()
        self._motor = rev.SparkMax(
            ports.CAN.arm_motor, rev.SparkMax.MotorType.kBrushless
        )

        self.arm_switch_max = Switch(
            Switch.Type.NormallyOpen,
            ports.DIO.arm_switch_max,
        )

    def move_up(self):
        self._motor.set(self.speed_motor)


    def move_down(self):
        self._motor.set(-self.speed_motor)


    def maintain(self):
        self._motor.set(self.speed_maintain)

    def stop(self):
        self._motor.stopMotor()


    def is_up(self) -> bool:
        return self.arm_switch_max.isPressed()

