import logging
import psycopg2.extras

log = logging.getLogger(__name__)


def batch_upsert(cnx, sql, records):
    with cnx:
        with cnx.cursor() as cur:
            log.info(f'Saving {len(records)} records to Postgres')
            psycopg2.extras.execute_batch(cur, sql, records)


def insert_activity_additional(cnx, record):
    sql = '''
        insert into activity_additional (
            activity_category, activity_date, activity_focus, activity_pk, activity_type,
            description, duration_minutes, employee_id, focus
        ) values (
            %(activity_category)s, %(activity_date)s, %(activity_focus)s, %(activity_pk)s, %(activity_type)s,
            %(description)s, %(duration_minutes)s, %(employee_id)s, %(focus)s
        )
    '''
    with cnx:
        with cnx.cursor() as cur:
            cur.execute(sql, record)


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
    batch_upsert(cnx, sql, records)


def batch_upsert_sf_users(cnx, records):
    sql = '''
        insert into sf_users (
            user_key, id, employee_id, last_modified_at
        ) values (
            %(user_key)s, %(id)s, %(employee_id)s, %(last_modified_at)s
        ) on conflict (user_key) do update set
            id = %(id)s, employee_id = %(employee_id)s, last_modified_at = %(last_modified_at)s
    '''
    batch_upsert(cnx, sql, records)


def batch_upsert_vh_activities(cnx, records):
    sql = '''
        insert into vh_activities (
            activity_key, activity_id, owner_id, is_deleted, activity_name,
            currency_iso_code, created_at, created_by_id, last_modified_at, last_modified_by_id,
            account_id, created_stage, activity_date, description, focus, duration_hours,
            opportunity_id, presales_stage, source, status, activity_type, activity_focus,
            account_key, opportunity_key
        ) values (
            %(activity_key)s, %(activity_id)s, %(owner_id)s, %(is_deleted)s::boolean, %(activity_name)s,
            %(currency_iso_code)s, %(created_at)s, %(created_by_id)s, %(last_modified_at)s, %(last_modified_by_id)s,
            %(account_id)s, %(created_stage)s, %(activity_date)s, %(description)s, %(focus)s, %(duration_hours)s,
            %(opportunity_id)s, %(presales_stage)s, %(source)s, %(status)s, %(activity_type)s, %(activity_focus)s,
            %(account_key)s, %(opportunity_key)s
        ) on conflict (activity_key) do update set
            activity_id = %(activity_id)s, owner_id = %(owner_id)s, is_deleted = %(is_deleted)s::boolean,
            activity_name = %(activity_name)s, currency_iso_code = %(currency_iso_code)s, created_at = %(created_at)s,
            created_by_id = %(created_by_id)s, last_modified_at = %(last_modified_at)s,
            last_modified_by_id = %(last_modified_by_id)s, account_id = %(account_id)s,
            created_stage = %(created_stage)s, activity_date = %(activity_date)s, description = %(description)s,
            focus = %(focus)s, duration_hours = %(duration_hours)s, opportunity_id = %(opportunity_id)s,
            presales_stage = %(presales_stage)s, source = %(source)s, status = %(status)s,
            activity_type = %(activity_type)s, activity_focus = %(activity_focus)s, account_key = %(account_key)s,
            opportunity_key = %(opportunity_key)s
    '''
    batch_upsert(cnx, sql, records)


def batch_upsert_wd_on_leave(cnx, records):
    sql = '''
        insert into wd_on_leave (employee_id, on_leave_date) values (%(employee_id)s, %(on_leave_date)s)
        on conflict (employee_id, on_leave_date) do nothing
    '''
    batch_upsert(cnx, sql, records)


def get_sf_users_max_last_modified_at(cnx):
    sql = '''
        select max(last_modified_at) max_last_modified_at from sf_users
    '''
    with cnx:
        with cnx.cursor() as cur:
            cur.execute(sql)
            row = cur.fetchone()
    if row is not None:
        return row.get('max_last_modified_at')


def get_vh_activities_max_last_modified_at(cnx):
    sql = '''
        select max(last_modified_at) max_last_modified_at from vh_activities
    '''
    with cnx:
        with cnx.cursor() as cur:
            cur.execute(sql)
            row = cur.fetchone()
    if row is not None:
        return row.get('max_last_modified_at')


def get_wd_on_leave_max_date(cnx):
    sql = '''
        select max(on_leave_date) max_on_leave_date from wd_on_leave
    '''
    with cnx:
        with cnx.cursor() as cur:
            cur.execute(sql)
            row = cur.fetchone()
    if row is not None:
        return row.get('max_on_leave_date')
