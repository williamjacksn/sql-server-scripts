import logging
import psycopg2.extras

log = logging.getLogger(__name__)


def get_connection(connection_string: str):
    cnx = psycopg2.connect(connection_string, cursor_factory=psycopg2.extras.DictCursor)
    return cnx


def get_sf_opportunities_max_last_modified_at(cnx):
    sql = '''
        select max(opportunity_last_modified_at) max_last_modified_at
        from sf_opportunities
    '''
    with cnx:
        with cnx.cursor() as cur:
            cur.execute(sql)
            row = cur.fetchone()
    if row is None:
        return
    return row.get('max_last_modified_at')


def batch_upsert_sf_opportunities(cnx, records):
    sql = '''
        insert into sf_opportunities (
            opportunity_id, opportunity_number, opportunity_name, account_country, account_id,
            account_name, opportunity_stage, opportunity_close_date, opportunity_created_at,
            opportunity_last_modified_at, account_manager_name, account_manager_email,
            opportunity_products
        ) values (
            %(opportunity_id)s, %(opportunity_number)s, %(opportunity_name)s, %(account_country)s, %(account_id)s,
            %(account_name)s, %(opportunity_stage)s, %(opportunity_close_date)s, %(opportunity_created_at)s,
            %(opportunity_last_modified_at)s, %(account_manager_name)s, %(account_manager_email)s,
            %(opportunity_products)s
        ) on conflict (opportunity_id) do update set
            opportunity_number = %(opportunity_number)s, opportunity_name = %(opportunity_name)s,
            account_country = %(account_country)s, account_id = %(account_id)s, account_name = %(account_name)s,
            opportunity_stage = %(opportunity_stage)s, opportunity_close_date = %(opportunity_close_date)s,
            opportunity_created_at = %(opportunity_created_at)s,
            opportunity_last_modified_at = %(opportunity_last_modified_at)s,
            account_manager_name = %(account_manager_name)s, account_manager_email = %(account_manager_email)s,
            opportunity_products = %(opportunity_products)s
    '''
    with cnx:
        with cnx.cursor() as cur:
            log.info(f'Saving {len(records)} records to Postgres')
            psycopg2.extras.execute_batch(cur, sql, records)
