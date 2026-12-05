#Login page

class Login:
    def __init__(self,name,__pin):
        self.name = name
        self.pin = __pin

    def getAccess(self,pin):
        if pin == self.pin:
            return True

        