FROM python:3.12.2-alpine3.19

# https://learn.microsoft.com/en-us/sql/connect/odbc/linux-mac/installing-the-microsoft-odbc-driver-for-sql-server
ARG MSODBCSQL_FILE="msodbcsql18_18.3.2.1-1_amd64.apk"
ARG MSODBCSQL_URL="https://download.microsoft.com/download/3/5/5/355d7943-a338-41a7-858d-53b259ea33f5/${MSODBCSQL_FILE}"

RUN /usr/bin/wget "${MSODBCSQL_URL}" \
 && /bin/echo " " | /sbin/apk add --allow-untrusted --no-cache "${MSODBCSQL_FILE}" \
 && /bin/rm "${MSODBCSQL_FILE}"

# msodbc connections require libcurl
RUN /sbin/apk add --no-cache libcurl

# psycopg2 requires libpq
RUN /sbin/apk add --no-cache libpq

RUN /usr/sbin/adduser -g python -D python

USER python
RUN /usr/local/bin/python -m venv /home/python/venv

COPY --chown=python:python requirements.txt /home/python/sql-server-scripts/requirements.txt
RUN /home/python/venv/bin/pip install --no-cache-dir --requirement /home/python/sql-server-scripts/requirements.txt

ENV PATH="/home/python/venv/bin:${PATH}" \
    PYTHONDONTWRITEBYTECODE="1" \
    PYTHONUNBUFFERED="1" \
    TZ="Etc/UTC"

COPY --chown=python:python az /home/python/sql-server-scripts/az
COPY --chown=python:python pg /home/python/sql-server-scripts/pg
COPY --chown=python:python common.py /home/python/sql-server-scripts/common.py
COPY --chown=python:python get-sf-accounts.py /home/python/sql-server-scripts/get-sf-accounts.py
COPY --chown=python:python get-sf-opportunities.py /home/python/sql-server-scripts/get-sf-opportunities.py
COPY --chown=python:python get-sf-opportunities-for-ops-web.py /home/python/sql-server-scripts/get-sf-opportunities-for-ops-web.py
COPY --chown=python:python get-sf-users.py /home/python/sql-server-scripts/get-sf-users.py
COPY --chown=python:python get-vh-activities.py /home/python/sql-server-scripts/get-vh-activities.py
COPY --chown=python:python get-vh-activities-old.py /home/python/sql-server-scripts/get-vh-activities-old.py
COPY --chown=python:python get-wd-employees.py /home/python/sql-server-scripts/get-wd-employees.py
COPY --chown=python:python get-wd-on-leave.py /home/python/sql-server-scripts/get-wd-on-leave.py

LABEL org.opencontainers.image.authors="William Jackson <wjackson@informatica.com>" \
      org.opencontainers.image.source="https://bitb.informatica.com/projects/TS/repos/sql-server-scripts"
