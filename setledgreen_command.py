from commands2 import Command, InstantCommand
from wpilib import Timer
from ledsubsystem import LEDSubsystem
from commands2 import Command
class SetLedGreenCommand(Command):
    """
    Command to shoot a note that is currently held in the indexer

    Runs for the specified amount of time RUN_DURATION
    """

    RUN_DURATION = 1.1

    def __init__(self, ledsystem: LEDSubsystem) -> None:
        super().__init__()
        self.ledsystem = ledsystem
        self.addRequirements(self.ledsystem)
        
       
        
    def initialize(self):
        pass
        

    def execute(self):
        # Once the shooter is up to speed, index the notes
        # if self._shooter.shooter_at_speed():
        self.ledsystem.make_green()

            

    def isFinished(self) -> bool:
        return False

    def end(self, interrupted: bool):
        pass


