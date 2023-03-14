import logging
import os
import psycopg2.extras

log = logging.getLogger(__name__)


def get_connection():
    cnx = psycopg2.connect(os.getenv('PGSQL_DSN'), cursor_factory=psycopg2.extras.DictCursor)
    return cnx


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


def batch_upsert_employees(cnx, records):
    sql = '''
        insert into wd_current (
            snap_date, employee_id, employee_name, last_name, first_name, business_title,
            worker_status, employee_type, job_code, job_title, job_family, cost_center,
            cost_center_number, cost_center_name, function_hierarchy, function, sub_function,
            infa_business_unit, infa_business_unit_head, manager, work_location,
            work_location_country, region, subregion, hire_date, business_unit,
            length_of_service, hrbp_name, hrbp_name_by_location, management_level,
            work_location_state, vp_person_rolls_up_to, svp_person_rolls_up_to, evp_person_rolls_up_to,
            job_profile, direct_reports_with_cntrcts, direct_reports_without_cntrcts, manager_level_01,
            manager_level_02, manager_level_03, manager_level_04, manager_level_05,
            manager_level_06, manager_level_07, manager_level_08, cost_center_hierarchy,
            email_primary_work, bu_executive, contingent_worker_type, cntngnt_worker_current_active,
            term_date, cost_center_hier_as_of_term_dt, continuous_service_date, manager_id,
            supervisory_organization, country, time_in_job_profile, uar_entrydate,
            uar_timeinuarjobprofile, uar_entryjobcode, positionid, worker_type, user_alias
        ) values (
            %(snap_date)s, %(employee_id)s, %(employee_name)s, %(last_name)s, %(first_name)s, %(business_title)s,
            %(worker_status)s, %(employee_type)s, %(job_code)s, %(job_title)s, %(job_family)s, %(cost_center)s,
            %(cost_center_number)s, %(cost_center_name)s, %(function_hierarchy)s, %(function)s, %(sub_function)s,
            %(infa_business_unit)s, %(infa_business_unit_head)s, %(manager)s, %(work_location)s,
            %(work_location_country)s, %(region)s, %(subregion)s, %(hire_date)s, %(business_unit)s,
            %(length_of_service)s, %(hrbp_name)s, %(hrbp_name_by_location)s, %(management_level)s,
            %(work_location_state)s, %(vp_person_rolls_up_to)s, %(svp_person_rolls_up_to)s, %(evp_person_rolls_up_to)s,
            %(job_profile)s, %(direct_reports_with_cntrcts)s, %(direct_reports_without_cntrcts)s, %(manager_level_01)s,
            %(manager_level_02)s, %(manager_level_03)s, %(manager_level_04)s, %(manager_level_05)s,
            %(manager_level_06)s, %(manager_level_07)s, %(manager_level_08)s, %(cost_center_hierarchy)s,
            %(email_primary_work)s, %(bu_executive)s, %(contingent_worker_type)s, %(cntngnt_worker_current_active)s,
            %(term_date)s, %(cost_center_hier_as_of_term_dt)s, %(continuous_service_date)s, %(manager_id)s,
            %(supervisory_organization)s, %(country)s, %(time_in_job_profile)s, %(uar_entrydate)s,
            %(uar_timeinuarjobprofile)s, %(uar_entryjobcode)s, %(positionid)s, %(worker_type)s, %(user_alias)s
        ) on conflict (employee_id, hire_date) do update set
            snap_date = %(snap_date)s, employee_name = %(employee_name)s, last_name = %(last_name)s,
            first_name = %(first_name)s, business_title = %(business_title)s, worker_status = %(worker_status)s,
            employee_type = %(employee_type)s, job_code = %(job_code)s, job_title = %(job_title)s,
            job_family = %(job_family)s, cost_center = %(cost_center)s, cost_center_number = %(cost_center_number)s,
            cost_center_name = %(cost_center_name)s, function_hierarchy = %(function_hierarchy)s,
            function = %(function)s, sub_function = %(sub_function)s, infa_business_unit = %(infa_business_unit)s,
            infa_business_unit_head = %(infa_business_unit_head)s, manager = %(manager)s,
            work_location = %(work_location)s, work_location_country = %(work_location_country)s, region = %(region)s,
            subregion = %(subregion)s, business_unit = %(business_unit)s, length_of_service = %(length_of_service)s,
            hrbp_name = %(hrbp_name)s, hrbp_name_by_location = %(hrbp_name_by_location)s,
            management_level = %(management_level)s, work_location_state = %(work_location_state)s,
            vp_person_rolls_up_to = %(vp_person_rolls_up_to)s, svp_person_rolls_up_to = %(svp_person_rolls_up_to)s,
            evp_person_rolls_up_to = %(evp_person_rolls_up_to)s, job_profile = %(job_profile)s,
            direct_reports_with_cntrcts = %(direct_reports_with_cntrcts)s,
            direct_reports_without_cntrcts = %(direct_reports_without_cntrcts)s,
            manager_level_01 = %(manager_level_01)s, manager_level_02 = %(manager_level_02)s,
            manager_level_03 = %(manager_level_03)s, manager_level_04 = %(manager_level_04)s,
            manager_level_05 = %(manager_level_05)s, manager_level_06 = %(manager_level_06)s,
            manager_level_07 = %(manager_level_07)s, manager_level_08 = %(manager_level_08)s,
            cost_center_hierarchy = %(cost_center_hierarchy)s, email_primary_work = %(email_primary_work)s,
            bu_executive = %(bu_executive)s, contingent_worker_type = %(contingent_worker_type)s,
            cntngnt_worker_current_active = %(cntngnt_worker_current_active)s, term_date = %(term_date)s,
            cost_center_hier_as_of_term_dt = %(cost_center_hier_as_of_term_dt)s,
            continuous_service_date = %(continuous_service_date)s, manager_id = %(manager_id)s,
            supervisory_organization = %(supervisory_organization)s, country = %(country)s,
            time_in_job_profile = %(time_in_job_profile)s, uar_entrydate = %(uar_entrydate)s,
            uar_timeinuarjobprofile = %(uar_timeinuarjobprofile)s, uar_entryjobcode = %(uar_entryjobcode)s,
            positionid = %(positionid)s, worker_type = %(worker_type)s, user_alias = %(user_alias)s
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
            id, opportunity_number, stage_name, last_modified_at, is_deleted
        ) values (
            %(id)s, %(opportunity_number)s, %(stage_name)s, %(last_modified_at)s, %(is_deleted)s::bool
        ) on conflict (id) do update set
            opportunity_number = %(opportunity_number)s, stage_name = %(stage_name)s,
            last_modified_at = %(last_modified_at)s, is_deleted = %(is_deleted)s::bool
    '''
    with cnx:
        with cnx.cursor() as cur:
            log.info(f'Saving {len(records)} records to Postgres')
            psycopg2.extras.execute_batch(cur, sql, records)
