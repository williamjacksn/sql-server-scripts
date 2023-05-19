import apscheduler.schedulers.blocking
import azsql
import datetime
import notch
import os
import pgcnx
import pg_data_lake_presales
import signal
import sys
import time

log = notch.make_log('sql_server_scripts.get_vh_activities')


def human_duration(duration: int) -> str:
    if duration > 60:
        minutes = duration // 60
        seconds = duration % 60
        return f'{minutes}m{seconds}s'
    return f'{duration}s'


def main_job(repeat_interval_hours: int = None):
    start = time.monotonic()
    log.info('Running the main job')

    az_cnx = azsql.get_connection()
    pg_cnx = pgcnx.get_connection(os.getenv('PGSQL_DSN'))

    modified_at_start = pg_data_lake_presales.get_activity_max_modified_at(pg_cnx)
    if modified_at_start is None:
        modified_at_start = datetime.datetime(2000, 1, 1, tzinfo=datetime.timezone.utc)

    records = []
    total = 0

    for row in azsql.get_vh_activities(az_cnx, modified_at_start):
        total += 1
        records.append(row)
        if len(records) > 999:
            pg_data_lake_presales.batch_upsert_activity(pg_cnx, records)
            records = []

    if len(records) > 0:
        pg_data_lake_presales.batch_upsert_activity(pg_cnx, records)
        pass

    log.info(f'Total records: {total}')

    if repeat_interval_hours:
        plural = 's'
        if repeat_interval_hours == 1:
            plural = ''
        repeat_message = f'see you again in {repeat_interval_hours} hour{plural}'
    else:
        repeat_message = 'quitting'
    duration = int(time.monotonic() - start)
    log.info(f'Main job complete in {human_duration(duration)}, {repeat_message}')


def main():
    repeat = os.getenv('REPEAT', 'false').lower() in ('1', 'on', 'true', 'yes')
    if repeat:
        repeat_interval_hours = int(os.getenv('REPEAT_INTERVAL_HOURS', '12'))
        log.info(f'This job will repeat every {repeat_interval_hours} hours')
        log.info('Change this value by setting the REPEAT_INTERVAL_HOURS environment variable')
        scheduler = apscheduler.schedulers.blocking.BlockingScheduler()
        scheduler.add_job(main_job, 'interval', args=[repeat_interval_hours], hours=repeat_interval_hours)
        scheduler.add_job(main_job, args=[repeat_interval_hours])
        scheduler.start()
    else:
        main_job()


def handle_sigterm(_signal, _frame):
    sys.exit()


if __name__ == '__main__':
    signal.signal(signal.SIGTERM, handle_sigterm)
    main()
