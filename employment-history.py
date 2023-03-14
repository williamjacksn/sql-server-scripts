import argparse
import azsql
import notch

log = notch.make_log('employment-history')

parser = argparse.ArgumentParser()
parser.add_argument('employee_id')
args = parser.parse_args()

cnx = azsql.get_connection()

for row in azsql.get_wd_employee_history(cnx, args.employee_id):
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
