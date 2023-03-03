import azsql
import notch
import os
import psycopg2.extras
import pyodbc

log = notch.make_log('sf-opportunity-facts-to-lake')

psql_cnx = psycopg2.connect(os.getenv('PSQL_DSN'), cursor_factory=psycopg2.extras.DictCursor)

ms_cnx = azsql.get_connection()
cur: pyodbc.Cursor = ms_cnx.cursor()

sql = '''
    select id, new_org_opportunity_number__c, stagename
    from sales_ent.opportunity_n_dim_bt
'''

src_rows = []

log.info('Getting data from MS SQL')
for row in cur.execute(sql):
    if row.id:
        src_rows.append({
            'id': row.id,
            'opportunity_number': row.new_org_opportunity_number__c,
            'stage_name': row.stagename,
        })

log.info(f'Sending {len(src_rows)} records to Postgres')

with psql_cnx:
    with psql_cnx.cursor() as psql_cur:
        psql_cur.execute('truncate table sf_op_facts')
        sql = '''
            insert into sf_op_facts (
                id, opportunity_number, stage_name
            ) values (
                %(id)s, %(opportunity_number)s, %(stage_name)s
            )
        '''
        psycopg2.extras.execute_batch(psql_cur, sql, src_rows)

psql_cnx.close()
