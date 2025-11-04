#  Hydration Reminder – Stay Healthy, Stay Hydrated!

This simple **Python desktop reminder** helps you remember to drink water at regular intervals.  
It pops up a notification, plays a system sound, and even speaks a friendly reminder using **text-to-speech (TTS)**.  

---

##  Features

-  Desktop notification using `plyer`
-  System sound alert with `winsound`
-  Voice reminder using `pyttsx3`
-  Customizable time interval (default: every 1 hour)

---

##  How It Works

1. Every specified time interval (default: 3600 seconds), it:
   - Shows a system notification.
   - Plays a short alert sound.
   - Uses your computer’s voice engine to say:  
     _“Time to drink water! Stay hydrated.”_

---

##  Requirements

### Install dependencies:
```bash
pip install plyer pyttsx3

Run the Program:
```bash
python hydration_reminder.py