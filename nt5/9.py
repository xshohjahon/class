class Device:
    def turn_on(self):
        return 'on'

class Camera:
    def take_picter(self):
        return 'taking a picter'

class Phone(Device,Camera):
    def __init__(self):
        Device.__init__(self)
        Camera.__init__(self)


iphone=Phone()
print(iphone.turn_on())
print(iphone.take_picter())