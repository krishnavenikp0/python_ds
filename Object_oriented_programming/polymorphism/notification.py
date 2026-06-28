

class Notification:

    def send(self,message):
        print("sending notification",message)

class Email(Notification):

    def send(self,message):
        print("sending notification via email",message)

class WhatsApp(Notification):
    
    def send(self,message):
        print("sending notification via whatsapp",message)

email_instance = Email()
email_instance.send("You have an interview tomorrow")

wa_instanse = WhatsApp()
wa_instanse.send("You have an interview tomorrow")
