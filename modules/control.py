from commands2.cmd import parallel

from modules.hardware import HardwareModule
from ultime.module import Module
from commands.arm.refuel import Refuel
from commands.arm.drop import Drop
from commands.arm.move_up import Move_up
from commands.arm.move_down import Move_down
from commands.claw.grab import Grab
from commands.claw.ungrab import Ungrab
from commands.slider.left import SlideLeft
from commands.slider.right import SlideRight


class ControlModule(Module):
    def __init__(
        self,
        hardware: HardwareModule,
    ):
        super().__init__()

        """
        Pilot's buttons
        """
        hardware.controller.a().onTrue(Refuel(hardware.claw, hardware.arm))
        hardware.controller.y().onTrue(Drop(hardware.claw, hardware.arm))

        hardware.controller.rightBumper().whileTrue(Move_up(hardware.arm))
        hardware.controller.leftBumper().whileTrue(Move_down(hardware.arm))

        hardware.controller.rightTrigger().whileTrue(SlideRight(hardware.slider))
        hardware.controller.leftTrigger().whileTrue(SlideLeft(hardware.slider))

        hardware.controller.x().whileTrue(Grab(hardware.claw))
        hardware.controller.b().whileTrue(Ungrab(hardware.claw))
