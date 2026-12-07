import argparse
import sqlite3

def errors_per_service(cur):
    cur.execute("SELECT service, COUNT(*) AS errors FROM logs WHERE level = 'ERROR' GROUP BY service ORDER BY errors DESC")
    rows = cur.fetchall()
    for row in rows:
        print(row[0],row[1])

def errors_per_hour(cur):
    cur.execute("SELECT strftime('%H', timestamp) AS hour, COUNT(*) AS errors FROM logs WHERE level = 'ERROR' GROUP BY hour ORDER BY hour")
    rows = cur.fetchall()
    for row in rows:
        print(row[0],row[1])


conn = sqlite3.connect("logs.db")
cur = conn.cursor()

parser = argparse.ArgumentParser()
parser.add_argument("--errors-per-service", action="store_true")
parser.add_argument("--errors-per-hour",action="store_true")
args = parser.parse_args() 
if args.errors_per_service:
    errors_per_service(cur)
elif args.errors_per_hour:
    errors_per_hour(cur)



conn.close()


