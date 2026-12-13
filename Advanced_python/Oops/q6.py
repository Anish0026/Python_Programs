class train:
    def book(self,trainno,fro,to):
        self.trainno=trainno
        self.fro=fro
        self.to=to
        print(f"Tickite is booked for the tarin no {self.trainno} from {self.fro} to {self.to} ")
    def getstatus(self):
        pass
    def getfare(self,traino,fro,to):
        pass

book1=train()
book1.book(8970,"Bagnan","Kharagpur")
