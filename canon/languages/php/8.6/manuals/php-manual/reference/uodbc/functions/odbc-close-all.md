<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-close-all.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_close_all

Close all ODBC connections

# Description

    void odbc_close_all()

`odbc_close_all` will close down all connections to database server(s).

# Parameters

# Return Values

# Notes

> [!NOTE]
> This function will fail if there are open transactions on a connection. This connection will remain open in this case.
