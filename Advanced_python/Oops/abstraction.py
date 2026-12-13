class Car:
    def __init__(self):
        self.clutch=False
        self.brk=False
        self.peak=False
    def start(self):
        self.clutch=True
        self.peak=True
        print("Car is started....")
csr1=Car()
csr1.start()
