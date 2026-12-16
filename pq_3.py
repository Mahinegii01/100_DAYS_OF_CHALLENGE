#calculate total seconds into hours, minutes and seconds
sec = int (input("enter seconds:"))
hour = sec//3600
remaining_sec = sec%3600

minutes = remaining_sec//60
remaining_seconds_left = remaining_sec%60
print("Hours:", hour)
print("Minutes:", minutes)
print("Seconds:", remaining_seconds_left)
