from commands2 import Subsystem
import wpilib


class LEDSubsystem(Subsystem):
    def __init__(self) -> None:
        super().__init__()
        self.kLEDBuffer = 5
        self.LED = wpilib.AddressableLED(9)
        self.ledData = [wpilib.AddressableLED.LEDData() for _ in range(self.kLEDBuffer)]
        self.rainbowFirstPixelHue = 0
        self.LED.setLength (self.kLEDBuffer)
        self.LED.setData (self.ledData)
        self.LED.start()

    def make_green(self) :
        for i in range(self.kLEDBuffer):
            hue=240
            
            self.ledData[i].setRGB(0,255,0)#setHSV(int(hue), 255, 128)
            self.LED.setData(self.ledData)
            

    
    def make_red(self):
        for i in range(self.kLEDBuffer):
            hue=240
            self.ledData[i].setRGB(255, 0, 0) # setHSV(int(hue), 255, 180)
            self.LED.setData(self.ledData)



    

