import time
timestamp=time.strftime('%H:%M:%S')
print(timestamp)
hour=int(time.strftime('%H'))
minute=int(time.strftime('%M'))
second=int(time.strftime('%S'))
if(hour>=12 and hour<17):
    print("good afternoon")
elif(hour>=21 or hour<3):
    print("good night")  
elif(hour>=3 and hour<12):
    print("good morning")
else:
    print("good evening")    
