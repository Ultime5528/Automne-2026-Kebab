from subsystems.arm import Arm
from ultime.autoproperty import autoproperty
from ultime.command import Command
import wpilib

class Move_down(Command):

    duration = autoproperty(2.5)
    def __init__(self, arm: Arm):
        super().__init__()
        self.arm = arm
        self.timer = wpilib.Timer()
        self.addRequirements(self.arm)

    def initialize(self):
        self.timer.restart()

    def execute(self):
        self.arm.move_down()

    def isFinished(self) -> bool:
        return self.timer.hasElapsed(self.duration)


    def end(self, interrupted: bool):
        self.arm.stop()
