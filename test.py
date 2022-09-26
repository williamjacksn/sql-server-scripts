import notch
import db

log = notch.make_log('sql-test')

cnx = db.get_connection()
cur = cnx.cursor()
cur.execute('select @@version')
row = cur.fetchone()
while row:
    log.info(row[0])
    row = cur.fetchone()
