import sqlite3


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
    skipped = 0
    rows = []
    for line in r:
        result = parse_line(line)
        if result == None:
            skipped+=1
        else:
            rows.append(result)

conn = sqlite3.connect("logs.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS logs")
cur.execute("CREATE TABLE logs(id INTEGER PRIMARY KEY, timestamp TEXT, level TEXT, service TEXT, message TEXT)")
cur.executemany("INSERT INTO logs (timestamp,level,service,message) VALUES (?,?,?,?)" ,rows)
conn.commit()
cur.execute("SELECT COUNT(*) FROM logs")
in_db = cur.fetchone()[0]
print(f"Loaded {len(rows)} lines, skipped {skipped} corrupted lines.")
print(f"Rows in database: {in_db}")
conn.close()