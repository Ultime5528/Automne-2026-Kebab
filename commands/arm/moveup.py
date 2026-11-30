from subsystems.arm import Arm
from ultime.autoproperty import autoproperty
from ultime.command import Command


class MoveUp(Command):
    def __init__(self, arm: Arm):
        super().__init__()
        self.arm = arm
        self.addRequirements(self.arm)

    def execute(self):
        if self.arm.get_position() > self.arm.position_before_switch:
            self.arm.move_up()
        else:
            self.arm.slow_move_up()

    def isFinished(self) -> bool:
        return self.arm.is_up()

    def end(self, interrupted: bool):
        self.arm.stop()
        self.arm.reset()
