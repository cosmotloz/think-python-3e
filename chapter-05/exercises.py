#Exercise: The time module provides a function, also called time , that returns the number of seconds since the “Unix epoch,” which is January 1, 
#1970, 00:00:00 UTC (Coordinated Universal Timee. Use floor division and the modulus operator to compute the number of days since January 1, 1970, 
#and the current time of day in hours, minutes, and seconds.

now = time()
hours = now // 3600
#one hour is 3600 seconds, we need to see how many "3600"s fit into the number of seconds provided by "now," ignoring the decimals
minutes = now // 60
#same logic, one minute is 60 seconds
seconds = now // 1
#we need to do this to ignore the decimals, clocks don't have decimals
end = (hours)%24
#we use the modulo operator, it works to establish loops.
end1 = (minutes)%60
end2 = (seconds)%60
print(str(int(end)) + ':' + str(int(end1)) + ':' + str(int(end2)))
#maybe there's a simpler way to do this that I don't know about...
