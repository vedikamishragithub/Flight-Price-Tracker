import requests
from dotenv import load_dotenv
import os


# Load environment variables from .env file
load_dotenv()


class NotificationManager:
    def __init__(self,message):
        self.Token =os.environ["NOTIFICATION_TOKEN"]
        self.id =  os.environ["NOTIFICATION_ID"]
        self.url = f"https://api.telegram.org/bot{self.Token}/sendMessage"
        self.message = message
    def send_mess(self):
         requests.post(
             self.url,
             data={
                 "chat_id": self.id,
                 "text": self.message
             })



