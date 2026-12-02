from subsystems.claw import Claw
from ultime.autoproperty import autoproperty
from ultime.command import Command
import wpilib

class Ungrab(Command):

    duration = autoproperty(2.5)

    def __init__(self, claw: Claw):
        super().__init__()
        self.claw = claw
        self.timer = wpilib.Timer()
        self.addRequirements(self.claw)

    def initialize(self):
        self.timer.restart()

    def execute(self):
        self.claw.ungrab()

    def isFinished(self) -> bool:
        return self.timer.hasElapsed(self.duration)

    def end(self, interrupted: bool):
        self.claw.stop()
