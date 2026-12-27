#Exercise: The time module provides a function, also called time , that returns the number of seconds since the “Unix epoch,” which is January 1, 
#1970, 00:00:00 UTC (Coordinated Universal Timee. Use floor division and the modulus operator to compute the number of days since January 1, 1970, 
#and the current time of day in hours, minutes, and seconds.

now = time()
hours = now // 3600
minutes = now // 60
seconds = now // 1
end = (hours)%24
end1 = (minutes)%60
end2 = (seconds)%60
print(str(int(end)) + ':' + str(int(end1)) + ':' + str(int(end2)))
