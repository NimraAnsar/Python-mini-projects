#PYTHON COUNTDOWN TIMER
import time
my_time=int(input("Enter the time in seconds:"))
for val in range (my_time,0,-1):
 sec=val % 60
 min=int((val /60)%60)
 hour=int((val /3600))
 print(f"{hour:02}:{min:02}:{sec:02}")
 time.sleep(1)
print("TIME UP!")