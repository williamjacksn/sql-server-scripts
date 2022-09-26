import os
import pyodbc


def get_connection(autocommit: bool = True) -> pyodbc.Connection:
    odbc_keywords = {
        'Authentication': 'ActiveDirectoryPassword',
        'Database': os.getenv('SQL_DATABASE'),
        'Driver': 'ODBC Driver 18 for SQL Server',
        'PWD': os.getenv('SQL_PWD'),
        'Server': os.getenv('SQL_SERVER'),
        'UID': os.getenv('SQL_UID'),
    }
    cnx_str = ';'.join(f'{k}={v}' for k, v in odbc_keywords.items())
    cnx: pyodbc.Connection = pyodbc.connect(cnx_str)
    cnx.autocommit = autocommit
    return cnx
