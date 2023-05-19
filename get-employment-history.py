import argparse
import az.cnx
import notch
import os

log = notch.make_log('sql_server_scripts.get_employment_history')

parser = argparse.ArgumentParser()
parser.add_argument('employee_id')
args = parser.parse_args()

cnx = az.cnx.get_connection(os.getenv('AZSQL_DSN'))

for row in az.cnx.get_wd_employee_history(cnx, args.employee_id):
    items = [
        row.get('SNAP_DATE').date(),
        row.get('EMPLOYEE_ID'),
        row.get('EMPLOYEE_NAME'),
        row.get('WORKER_STATUS'),
        row.get('LENGTH_OF_SERVICE'),
        row.get('JOB_TITLE'),
        row.get('TIME_IN_JOB_PROFILE'),
    ]
    log.info(' '.join([str(i) for i in items]))
