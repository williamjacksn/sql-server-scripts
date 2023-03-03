import argparse
import azsql
import notch
import pyodbc

log = notch.make_log('employment-history')

parser = argparse.ArgumentParser()
parser.add_argument('employee_id')
args = parser.parse_args()

sql = '''
    select *
    from enterprise.v_wd_public_hc_term_combined
    where employee_id = ?
    order by snap_date
'''

cnx = azsql.get_connection()
cur: pyodbc.Cursor = cnx.cursor()
for row in cur.execute(sql, args.employee_id):
    log.info(f'{row.SNAP_DATE.date()} {row.EMPLOYEE_ID} {row.EMPLOYEE_NAME} {row.WORKER_STATUS} {row.LENGTH_OF_SERVICE}')
