import logging
import psycopg2.extras

log = logging.getLogger(__name__)


def batch_upsert_activity(cnx, records: list[dict]):
    sql = '''
        insert into activity (
            opportunity_id, activity_id, activity_category, activity_sc, activity_type,
            activity_location, activity_qualifier, activity_note, activity_start_date,
            activity_duration, account_id, created_at, employee_number, sales_forecast_revenue,
            op_stage, op_forecast_category, modified_at, vh_activity_is_deleted
        ) values (
            %(opportunity_id)s, %(activity_id)s, %(activity_category)s, %(activity_sc)s, %(activity_type)s,
            %(activity_location)s, %(activity_qualifier)s, %(activity_note)s, %(activity_start_date)s,
            %(activity_duration)s, %(account_id)s, %(created_at)s, %(employee_number)s, %(sales_forecast_revenue)s,
            %(op_stage)s, %(op_forecast_category)s, %(modified_at)s, %(vh_activity_is_deleted)s::boolean
        ) on conflict (activity_id) do update set
            opportunity_id = %(opportunity_id)s, activity_category = %(activity_category)s,
            activity_sc = %(activity_sc)s, activity_type = %(activity_type)s, activity_location = %(activity_location)s,
            activity_qualifier = %(activity_qualifier)s, activity_note = %(activity_note)s,
            activity_start_date = %(activity_start_date)s, activity_duration = %(activity_duration)s,
            account_id = %(account_id)s, created_at = %(created_at)s, employee_number = %(employee_number)s,
            sales_forecast_revenue = %(sales_forecast_revenue)s, op_stage = %(op_stage)s,
            op_forecast_category = %(op_forecast_category)s, modified_at = %(modified_at)s,
            vh_activity_is_deleted = %(vh_activity_is_deleted)s::boolean
    '''
    with cnx:
        with cnx.cursor() as cur:
            log.info(f'Saving {len(records)} records to Postgres')
            psycopg2.extras.execute_batch(cur, sql, records)


def batch_upsert_sf_accounts(cnx, records):
    sql = '''
        insert into sf_account_facts (
            id, account_number, industry, last_modified_at, is_deleted
        ) values (
            %(id)s, %(account_number)s, %(industry)s, %(last_modified_at)s, %(is_deleted)s::bool
        ) on conflict (id) do update set
            account_number = %(account_number)s, industry = %(industry)s, last_modified_at = %(last_modified_at)s,
            is_deleted = %(is_deleted)s::bool
    '''
    with cnx:
        with cnx.cursor() as cur:
            log.info(f'Saving {len(records)} records to Postgres')
            psycopg2.extras.execute_batch(cur, sql, records)


def batch_upsert_sf_opportunities(cnx, records):
    sql = '''
        insert into sf_op_facts (
            close_date, id, is_deleted, last_modified_at, opportunity_number,
            presales_concern, sales_forecast_revenue_usd, stage_name, technical_differentiation
        ) values (
            %(close_date)s, %(id)s, %(is_deleted)s::boolean, %(last_modified_at)s, %(opportunity_number)s,
            %(presales_concern)s, %(sales_forecast_revenue_usd)s, %(stage_name)s, %(technical_differentiation)s
        ) on conflict (id) do update set
            close_date = %(close_date)s, is_deleted = %(is_deleted)s::boolean, last_modified_at = %(last_modified_at)s,
            opportunity_number = %(opportunity_number)s, presales_concern = %(presales_concern)s,
            sales_forecast_revenue_usd = %(sales_forecast_revenue_usd)s, stage_name = %(stage_name)s,
            technical_differentiation = %(technical_differentiation)s
    '''
    with cnx:
        with cnx.cursor() as cur:
            log.info(f'Saving {len(records)} records to Postgres')
            psycopg2.extras.execute_batch(cur, sql, records)


def delete_deleted_activities(cnx):
    log.info('Deleting records for deleted activities')
    sql = '''
        delete from activity
        where vh_activity_is_deleted is true
    '''
    with cnx:
        with cnx.cursor() as cur:
            cur.execute(sql)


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


def get_sf_account_max_last_modified_at(cnx):
    sql = '''
        select max(last_modified_at) max_last_modified_at
        from sf_account_facts
    '''
    with cnx:
        with cnx.cursor() as cur:
            cur.execute(sql)
            row = cur.fetchone()
    if row is None:
        return
    return row.get('max_last_modified_at')


def get_sf_opportunity_max_last_modified_at(cnx):
    sql = '''
        select max(last_modified_at) max_last_modified_at
        from sf_op_facts
    '''
    with cnx:
        with cnx.cursor() as cur:
            cur.execute(sql)
            row = cur.fetchone()
    if row is None:
        return
    return row.get('max_last_modified_at')
