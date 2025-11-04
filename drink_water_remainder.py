import time
from plyer import notification
import winsound
import pyttsx3

def remind_to_drink_water():
    notification.notify(
        title ='Hydration Reminder',
        message ='Time to drink water! Stay hydrated 💧',
        timeout=10  # Notification stays for 10 seconds
    )
    winsound.PlaySound("SystemExclamation", winsound.SND_ALIAS)
    
    # Initialize the text-to-speech engine
    engine = pyttsx3.init()
    engine.say("Time to drink water! Stay hydrated.")
    engine.runAndWait()

if __name__ == "__main__":
    while True:
        remind_to_drink_water()
        # time.sleep(60)  # Wait for 1 minutes (60 seconds)
        # time.sleep(900)  # Wait for 15 minutes (900 seconds)
        # time.sleep(1800)  # Wait for 30 minutes (1800 seconds)
        time.sleep(3600)  # Wait for 1 hour (3600 seconds)

