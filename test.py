import notch
import azsql

log = notch.make_log('sql-test')

cnx = azsql.get_connection()
cur = cnx.cursor()
cur.execute('select @@version')
row = cur.fetchone()
while row:
    log.info(row[0])
    row = cur.fetchone()
