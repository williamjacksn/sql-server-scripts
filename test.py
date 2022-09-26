import notch
import sql

log = notch.make_log('sql-test')

cnx = sql.get_connection()
cur = cnx.cursor()
cur.execute('select @@version')
row = cur.fetchone()
while row:
    log.info(row[0])
    row = cur.fetchone()
