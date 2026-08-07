import requests
class NotificationManager:
    def __init__(self,message):
        self.Token = "8691174187:AAGmjtN1TkohJVKPKvLuAY1H_V03PCZIsE4"
        self.id =  8853731200
        self.url = f"https://api.telegram.org/bot{self.Token}/sendMessage"
        self.message = message
    def send_mess(self):
         requests.post(
             self.url,
             data={
                 "chat_id": self.id,
                 "text": self.message
             })



