from subsystems.arm import Arm
from ultime.command import Command


class Maintain(Command):

    def __init__(self, arm: Arm):
        super().__init__()
        self.arm = arm
        self.addRequirements(self.arm)

    def execute(self):
        self.arm.maintain()

    def end(self, interrupted: bool):
        self.arm.stop()