FROM python:3.11.0-alpine3.16

ARG MSODBCSQL_FILE="msodbcsql18_18.1.1.1-1_amd64.apk"
ARG MSODBCSQL_URL="https://download.microsoft.com/download/b/9/f/b9f3cce4-3925-46d4-9f46-da08869c6486/${MSODBCSQL_FILE}"

RUN /usr/bin/wget "${MSODBCSQL_URL}" \
 && /bin/echo " " | /sbin/apk add --allow-untrusted --no-cache "${MSODBCSQL_FILE}" \
 && /bin/rm "${MSODBCSQL_FILE}"

RUN /sbin/apk add --no-cache libcurl

RUN /usr/sbin/adduser -g python -D python

USER python
RUN /usr/local/bin/python -m venv /home/python/venv

COPY --chown=python:python requirements.txt /home/python/sql-server-scripts/requirements.txt
RUN /home/python/venv/bin/pip install --no-cache-dir --requirement /home/python/sql-server-scripts/requirements.txt

ENV PATH="/home/python/venv/bin:${PATH}" \
    PYTHONDONTWRITEBYTECODE="1" \
    PYTHONUNBUFFERED="1" \
    TZ="Etc/UTC"

LABEL org.opencontainers.image.authors="William Jackson <wjackson@informatica.com>" \
      org.opencontainers.image.source="https://github.com/informatica-na-presales-ops/sql-server-scripts"
