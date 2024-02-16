import logging
import pyodbc

log = logging.getLogger(__name__)


def _row_to_dict(column_names, row):
    return dict(zip(column_names, row))


def get_connection(connection_string: str, autocommit: bool = True) -> pyodbc.Connection:
    cnx: pyodbc.Connection = pyodbc.connect(connection_string, timeout=60)
    cnx.autocommit = autocommit
    return cnx


def get_sf_accounts(cnx: pyodbc.Connection, last_modified_at_start):
    log.info(f'Getting salesforce accounts modified on or after {last_modified_at_start}')
    cur = cnx.cursor()
    sql = '''
        select
            id, industry, new_org_account_number__c account_number, lastmodifieddate last_modified_at,
            isdeleted is_deleted
        from sales_ent.account_n_dim_bt
        where lastmodifieddate >= ?
    '''
    cur.execute(sql, last_modified_at_start)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)


def get_sf_opportunities(cnx: pyodbc.Connection, last_modified_at_start):
    log.info(f'Getting Salesforce opportunities modified on or after {last_modified_at_start}')
    cur = cnx.cursor()
    sql = '''
        select
            closedate close_date, b.id, b.isdeleted is_deleted, lastmodifieddate last_modified_at,
            new_org_opportunity_number__c opportunity_number, vh2__presales_concern__c presales_concern,
            c.usd_deal_forecast_revenue__c sales_forecast_revenue_usd,
            coalesce(c.sales_substage_infaway_label, b.stagename) stage_name,
            vh2__technical_differentiation__c technical_differentiation
        from sales_ent.opportunity_n_dim_bt b
        left join sales_ent.opportunity_n_dim_ct c on c.opportunity_key = b.opportunity_key
        where b.id is not null and lastmodifieddate >= ?
    '''
    cur.execute(sql, last_modified_at_start)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)


def get_sf_opportunities_for_ops_web(cnx: pyodbc.Connection, last_modified_at_start):
    log.info(f'Getting salesforce opportunities modified on or after {last_modified_at_start}')
    cur = cnx.cursor()
    sql = '''
        with dp as (
            select distinct l.opportunity_key, p.name product_name
            from sales_ent.opportunitylineitem_n_fact_bt l
            left join sales_ent.product2_n_dim_bt p on p.product_key = l.product2_key
            where l.isdeleted = 0
        ),
        op as (
            select
                opportunity_key,
                string_agg(convert(nvarchar(max), product_name), '|') within group (order by product_name) opportunity_products
            from dp
            group by opportunity_key
        )
        select
            o.id opportunity_id,
            o.new_org_opportunity_number__c opportunity_number,
            o.name opportunity_name,
            a.billingcountry account_country,
            a.id account_id,
            a.name account_name,
            o.stagename opportunity_stage,
            c.sales_substage_infaway_label infaway_stage,
            o.closedate opportunity_close_date,
            o.createddate opportunity_created_at,
            o.lastmodifieddate opportunity_last_modified_at,
            case o.poc_required__c when 'No' then 0 when 'Yes' then 1 end poc_required,
            am.name account_manager_name,
            am.email account_manager_email,
            op.opportunity_products
        from sales_ent.opportunity_n_dim_bt o
        left join sales_ent.opportunity_n_dim_ct c on c.opportunity_key = o.opportunity_key
        left join sales_ent.account_n_dim_bt a on a.account_key = o.account_key and a.isdeleted = 0
        left join sales_ent.territory2_n_dim_bt t on t.territory_key = o.territory2_key and t.isdeleted = 0
        left join sales_ent.usertert2association_n_dim_bt ut on ut.territory_key = t.territory_key and ut.isdeleted = 0 and ut.roleinterritory2 = 'Account Manager'
        left join sales_ent.user_n_dim_bt am on am.user_key = ut.user_key and am.isactive = 1
        left join op on op.opportunity_key = o.opportunity_key
        where o.isdeleted = 0
          and o.new_org_opportunity_number__c is not null
          and o.lastmodifieddate >= ?
    '''
    cur.execute(sql, last_modified_at_start)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)


def get_sf_users(cnx: pyodbc.Connection, last_modified_at_start):
    log.info(f'Getting Salesforce users modified on or after {last_modified_at_start}')
    cur = cnx.cursor()
    sql = '''
        select
            user_key, id, employeenumber employee_id, lastmodifieddate last_modified_at
        from sales_ent.user_n_dim_bt
        where employeenumber is not null
        and lastmodifieddate >= ?
    '''
    cur.execute(sql, last_modified_at_start)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)


def get_vh_activities(cnx: pyodbc.Connection, last_modified_at_start):
    log.info(f'Getting Vivun Hero activities modified on or after {last_modified_at_start}')
    cur = cnx.cursor()
    sql = '''
        select
            a.vh2_hero_activity_key activity_key,
            a.id activity_id,
            a.ownerid owner_id,
            a.isdeleted is_deleted,
            a.name activity_name,
            a.currencyisocode currency_iso_code,
            a.createddate created_at,
            a.createdbyid created_by_id,
            a.dw_update_dt last_modified_at,
            a.lastmodifiedbyid last_modified_by_id,
            a.vh2__account__c account_id,
            a.vh2__created_stage__c created_stage,
            a.vh2__date__c activity_date,
            a.vh2__description__c as description,
            a.vh2__focus__c focus,
            a.vh2__hours__c duration_hours,
            a.vh2__opportunity__c opportunity_id,
            a.vh2__presales_stage__c presales_stage,
            a.vh2__source__c source,
            a.vh2__status__c status,
            a.vh2__type__c activity_type,
            a.activity_focus__c activity_focus,
            a.account_key,
            a.opportunity_key
        from sales_ent.vh2_hero_activity_n_dim_bt a
        where a.dw_update_dt >= ?
        order by a.dw_update_dt
    '''
    cur.execute(sql, last_modified_at_start)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)


def get_vh_activities_old(cnx: pyodbc.Connection, last_modified_at_start):
    log.info(f'Getting Vivun Hero activities modified on or after {last_modified_at_start}')
    cur = cnx.cursor()
    sql = '''
        select
            a.vh2__opportunity__c opportunity_id,
            null engagement_id,
            a.id activity_id,
            a.vh2__focus__c activity_category,
            u.name activity_sc,
            a.vh2__type__c activity_type,
            'Remote' activity_location,
            a.activity_focus__c activity_qualifier,
            a.vh2__description__c activity_note,
            a.vh2__date__c activity_start_date,
            a.vh2__hours__c * 60 activity_duration,
            null demo_product,
            a.vh2__account__c account_id,
            null marketing_campaign,
            a.createddate created_at,
            u.employeenumber employee_number,
            o.deal_forecast_revenue__c sales_forecast_revenue,
            null enablement_type,
            null op_substage,
            a.vh2__created_stage__c op_stage,
            o.forecastcategory op_forecast_category,
            null demo_on_unity,
            null success_activity_id,
            null ecosystem_resources_used,
            a.dw_update_dt modified_at,
            a.isdeleted vh_activity_is_deleted
        from sales_ent.vh2_hero_activity_n_dim_bt a
        left join sales_ent.user_n_dim_bt u on u.id = a.ownerid
        left join sales_ent.opportunity_n_dim_bt o on o.opportunity_key = a.opportunity_key
        where a.isdeleted = 0
          and a.dw_update_dt >= ?
        order by a.dw_update_dt
    '''
    cur.execute(sql, last_modified_at_start)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)


def get_wd_employee_history(cnx: pyodbc.Connection, employee_id: str):
    log.info(f'Getting Workday employee history for {employee_id}')
    cur = cnx.cursor()
    sql = '''
        select *
        from enterprise.v_wd_public_hc_term_combined
        where employee_id = ?
        order by snap_date
    '''
    cur.execute(sql, employee_id)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)


def get_wd_employee_info(cnx: pyodbc.Connection, employee_id: str):
    log.info(f'Getting Workday employee info for {employee_id}')
    cur = cnx.cursor()
    sql = '''
        select *
        from enterprise.v_current_wd_public_hc_term_combined
        where employee_id = ?
    '''
    cur.execute(sql, employee_id)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)


def get_wd_employees(cnx: pyodbc.Connection):
    log.info('Getting employee data from Azure EDW')
    cur = cnx.cursor()
    sql = '''
        select
            snap_date, employee_id, employee_name, last_name, first_name, business_title, worker_status, employee_type,
            job_code, job_title, job_family, cost_center, cost_center_number, cost_center_name, function_hierarchy,
            [function], sub_function, infa_business_unit, infa_business_unit_head, manager, work_location,
            work_location_country, region, subregion, hire_date, business_unit, length_of_service, hrbp_name,
            hrbp_name_by_location, management_level, work_location_state, vp_person_rolls_up_to, svp_person_rolls_up_to,
            evp_person_rolls_up_to, job_profile, direct_reports_with_cntrcts, direct_reports_without_cntrcts,
            manager_level_01, manager_level_02, manager_level_03, manager_level_04, manager_level_05, manager_level_06,
            manager_level_07, manager_level_08, cost_center_hierarchy, email_primary_work, bu_executive,
            contingent_worker_type, cntngnt_worker_current_active, term_date, cost_center_hier_as_of_term_dt,
            continuous_service_date, manager_id, supervisory_organization, country, time_in_job_profile, uar_entrydate,
            uar_timeinuarjobprofile, uar_entryjobcode, positionid, worker_type, user_alias
        from enterprise.v_current_wd_public_hc_term_combined
    '''
    cur.execute(sql)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)


def get_wd_leave_dates(cnx: pyodbc.Connection, snap_date_start):
    log.info(f'Getting employees on leave from Azure EDW after {snap_date_start}')
    cur = cnx.cursor()
    sql = '''
        select cast(snap_date as date) on_leave_date, employee_id
        from enterprise.v_wd_public_hc_term_combined
        where worker_status = 'On Leave'
        and snap_date > ?
        and datepart(dw, snap_date) between 2 and 6
    '''
    cur.execute(sql, snap_date_start)
    column_names = [column[0] for column in cur.description]
    for row in cur:
        yield _row_to_dict(column_names, row)
