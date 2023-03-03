import argparse
import azsql
import notch
import pyodbc

log = notch.make_log('employee-info')

parser = argparse.ArgumentParser()
parser.add_argument('employee_id')
args = parser.parse_args()

sql = '''
    select *
    from enterprise.v_current_wd_public_hc_term_combined
    where employee_id = ?
'''

cnx = azsql.get_connection()
cur: pyodbc.Cursor = cnx.cursor()
for row in cur.execute(sql, args.employee_id):
    log.info(f'employee_id: {row.EMPLOYEE_ID}')
    log.info(f'employee_name: {row.EMPLOYEE_NAME}')
    log.info(f'business_title: {row.BUSINESS_TITLE}')
