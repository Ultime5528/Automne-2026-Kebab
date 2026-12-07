from subsystems.arm import Arm
from ultime.command import Command
import wpilib

class Move_down(Command):

    def __init__(self, arm: Arm):
        super().__init__()
        self.arm = arm
        self.timer = wpilib.Timer()
        self.addRequirements(self.arm)

    def initialize(self):
        self.timer.restart()

    def execute(self):
        self.arm.move_down()

    def end(self, interrupted: bool):
        self.arm.stop()
