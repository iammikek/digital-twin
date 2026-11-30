<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_close

Close an ODBC connection

# Description

    void odbc_close(Odbc\Connection $odbc)

Closes down the connection to the database server.

# Parameters

`odbc`  

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Notes

> [!NOTE]
> This function will fail if there are open transactions on this connection. The connection will remain open in this case.
