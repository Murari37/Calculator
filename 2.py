from calendar import*
print(calendar(2026))
print(month(2026,1))
print(isleap(2024))
print(leapdays(2000,2026))
print(weekday(2026,1,1))
print(monthcalendar(2026,1))
print(monthrange(2026,12))
setfirstweekday(0)
print(firstweekday())
print(list(day_name))
print(list(month_name))




from time import*
print(gmtime(-1))
print(gmtime())
print(time())
print(ctime())
print(t)
print(mktime(t))
print("start.....")
start1=time()
sleep(20)
end=time()
print(end-start1)

for i in range(1,11):
    print(sleep(3)  )