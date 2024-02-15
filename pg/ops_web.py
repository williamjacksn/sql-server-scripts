import logging
import psycopg2.extras

log = logging.getLogger(__name__)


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
            account_country, account_id, account_manager_email, account_manager_name, account_name,
            infaway_stage, opportunity_close_date, opportunity_created_at, opportunity_id,
            opportunity_last_modified_at, opportunity_name, opportunity_number, opportunity_products,
            opportunity_stage, poc_required
        ) values (
            %(account_country)s, %(account_id)s, %(account_manager_email)s, %(account_manager_name)s, %(account_name)s,
            %(infaway_stage)s, %(opportunity_close_date)s, %(opportunity_created_at)s, %(opportunity_id)s,
            %(opportunity_last_modified_at)s, %(opportunity_name)s, %(opportunity_number)s, %(opportunity_products)s,
            %(opportunity_stage)s, %(poc_required)s::boolean
        ) on conflict (opportunity_id) do update set
            account_country = excluded.account_country, account_id = excluded.account_id,
            account_manager_email = excluded.account_manager_email,
            account_manager_name = excluded.account_manager_name, account_name = excluded.account_name,
            infaway_stage = excluded.infaway_stage, opportunity_close_date = excluded.opportunity_close_date,
            opportunity_created_at = excluded.opportunity_created_at,
            opportunity_last_modified_at = excluded.opportunity_last_modified_at,
            opportunity_name = excluded.opportunity_name, opportunity_number = excluded.opportunity_number,
            opportunity_products = excluded.opportunity_products, opportunity_stage = excluded.opportunity_stage,
            poc_required = excluded.poc_required::boolean
    '''
    with cnx:
        with cnx.cursor() as cur:
            log.info(f'Saving {len(records)} records to Postgres')
            psycopg2.extras.execute_batch(cur, sql, records)
