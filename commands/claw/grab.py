from subsystems.claw import Claw
from ultime.autoproperty import autoproperty
from ultime.command import Command


class Grab(Command):


    def __init__(self, claw: Claw):
        super().__init__()

        self.claw = claw
        self.addRequirements(self.claw)

    def execute(self):
        self.claw.grab()


    def end(self, interrupted: bool):
        self.claw.stop()
