<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-stmt-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_stmt_error

Returns a string containing the SQLSTATE returned by an SQL statement

# Description

    string db2_stmt_error([resource $stmt = null])

Returns a string containing the SQLSTATE value returned by an SQL statement.

If you do not pass a statement resource as an argument to `db2_stmt_error`, the driver returns the SQLSTATE value associated with the last attempt to return a statement resource, for example, from `db2_prepare` or `db2_exec`.

To learn what the SQLSTATE value means, you can issue the following command at a DB2 Command Line Processor prompt: `db2 '? sqlstate-value'`. You can also call `db2_stmt_errormsg` to retrieve an explicit error message and the associated SQLCODE value.

# Parameters

`stmt`  
A valid statement resource.

# Return Values

Returns a string containing an SQLSTATE value.

# See Also

db2_conn_error

db2_conn_errormsg

db2_stmt_errormsg
