# from datetime import datetime, timedelta

# # Time class
# class Time:
#     def __init__(self, hours, minutes):
#         self.hours = hours
#         self.minutes = minutes

# # Function to print bread ready time
# def printTime(currentTime, breadTime):
#     now = datetime.now()

#     # Add bread making time
#     ready_time = now + timedelta(hours=breadTime.hours,
#                                  minutes=breadTime.minutes)

#     print("Current Time :", now.strftime("%H:%M"))
#     print("Bread Ready At :", ready_time.strftime("%H:%M"))

# # Current time object (not used directly because datetime.now() gives current time)
# currentTime = Time(0, 0)

# # Bread maker takes 2 hours 30 minutes
# breadTime = Time(2, 30)

# # Function call
# printTime(currentTime, breadTime)

from datetime import datetime, timedelta

class Time:
    def __init__(self, h, m):
        self.h = h
        self.m = m

def printTime(currentTime, breadTime):
    ready = datetime.now() + timedelta(hours=breadTime.h, minutes=breadTime.m)

    print("Current Time:", currentTime.h, ":", currentTime.m)
    print("Bread Ready At:", ready.strftime("%H:%M"))

now = datetime.now()

currentTime = Time(now.hour, now.minute)
breadTime = Time(2, 30)

printTime(currentTime, breadTime)