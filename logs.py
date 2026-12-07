import argparse
import sqlite3

GROUPS = {"level":"level","service":"service","hour":"strftime('%H', timestamp)"}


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

def build_queries(args):

    conditions = []
    values = []
    if args.level:
        conditions.append("level = ?")
        values.append(args.level)
    if args.service:
        conditions.append("service = ?")
        values.append(args.service)
    if args.group_by:
        sql = f"SELECT {GROUPS[args.group_by]} AS grp, COUNT(*) AS total FROM logs"
    else:
        sql = "SELECT * FROM logs"

    if conditions:
        sql = sql + " WHERE "
        sql = sql + " AND ".join(conditions)

    if args.group_by:
        sql = sql + f" GROUP BY grp ORDER BY total DESC"

    if args.limit:
        sql += " LIMIT ?"
        values.append(args.limit)

    return sql,values

conn = sqlite3.connect("logs.db")
cur = conn.cursor()

parser = argparse.ArgumentParser()
parser.add_argument("--level")
parser.add_argument("--service")
parser.add_argument("--limit",type=int,default=20)
parser.add_argument("--group-by",choices=GROUPS.keys())
args = parser.parse_args() 
sql,values = build_queries(args)
cur.execute(sql,values)
for row in cur.fetchall():
    print(row)


conn.close()


