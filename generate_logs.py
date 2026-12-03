# 2026-12-01 14:32:07 ERROR auth wrong password for user maria
import datetime
import random


levels = ["INFO","WARNING","ERROR"]

weights = [75,20,5]

services = ["auth","payments","api"]

messages = ["user logged in", "payment completed", "slow response","wrong password","database timeout"]

date = datetime.datetime(2026,12,3)

with open ("app.log","w") as f:
    for i in range(50000):
        if i%400 == 0:
            f.write("co??uptEd l1n3 \n")
            continue
        level = random.choices(levels,weights)[0]
        service = random.choice(services)
        message = random.choice(messages)
        date += datetime.timedelta(seconds=random.randint(1,5))
        line = f"{date.strftime('%Y-%m-%d %H:%M:%S')} {level} {service} {message} \n"
        f.write(line)
