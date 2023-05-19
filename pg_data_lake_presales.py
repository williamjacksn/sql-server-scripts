import logging
import psycopg2.extras

log = logging.getLogger(__name__)


def batch_upsert_activity(cnx, records: list[dict]):
    sql = '''
        insert into activity (
            opportunity_id, activity_id, activity_category, activity_sc, activity_type,
            activity_location, activity_qualifier, activity_note, activity_start_date,
            activity_duration, account_id, created_at, employee_number, sales_forecast_revenue,
            op_stage, op_forecast_category, modified_at
        ) values (
            %(opportunity_id)s, %(activity_id)s, %(activity_category)s, %(activity_sc)s, %(activity_type)s,
            %(activity_location)s, %(activity_qualifier)s, %(activity_note)s, %(activity_start_date)s,
            %(activity_duration)s, %(account_id)s, %(created_at)s, %(employee_number)s, %(sales_forecast_revenue)s,
            %(op_stage)s, %(op_forecast_category)s, %(modified_at)s
        ) on conflict (activity_id) do update set
            opportunity_id = %(opportunity_id)s, activity_category = %(activity_category)s,
            activity_sc = %(activity_sc)s, activity_type = %(activity_type)s, activity_location = %(activity_location)s,
            activity_qualifier = %(activity_qualifier)s, activity_note = %(activity_note)s,
            activity_start_date = %(activity_start_date)s, activity_duration = %(activity_duration)s,
            account_id = %(account_id)s, created_at = %(created_at)s, employee_number = %(employee_number)s,
            sales_forecast_revenue = %(sales_forecast_revenue)s, op_stage = %(op_stage)s,
            op_forecast_category = %(op_forecast_category)s, modified_at = %(modified_at)s  
    '''
    with cnx:
        with cnx.cursor() as cur:
            log.info(f'Saving {len(records)} records to Postgres')
            psycopg2.extras.execute_batch(cur, sql, records)


def get_activity_max_modified_at(cnx):
    sql = '''
        select max(modified_at) max_modified_at from activity
    '''
    with cnx:
        with cnx.cursor() as cur:
            cur.execute(sql)
            row = cur.fetchone()
    if row is None:
        return
    return row.get('max_modified_at')
