levels = ["INFO","WARNING","ERROR"]

def parse_line(line):
    line = line.strip()
    parts = line.split(" ",4)
    if len(parts) !=5:
        return None
    if parts[2] in levels:
        timestamp = f"{parts[0]} {parts[1]}"
    else:
        return None
    return (timestamp,parts[2],parts[3],parts[4])




with open ("app.log","r") as r:
    count = 0
    rows = []
    for line in r:
        result = parse_line(line)
        if result == None:
            count+=1
        else:
            rows.append(result)

print(len(rows))
print(count)
print(rows[:3])