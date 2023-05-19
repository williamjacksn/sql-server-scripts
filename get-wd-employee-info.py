import argparse
import az.cnx
import notch
import os

log = notch.make_log('employee-info')

parser = argparse.ArgumentParser()
parser.add_argument('employee_id')
args = parser.parse_args()

cnx = az.cnx.get_connection(os.getenv('AZSQL_DSN'))

for row in az.cnx.get_wd_employee_info(cnx, args.employee_id):
    log.info(f'employee_id: {row.EMPLOYEE_ID}')
    log.info(f'employee_name: {row.EMPLOYEE_NAME}')
    log.info(f'business_title: {row.BUSINESS_TITLE}')
