<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_error

Get the last error code

# Description

    string odbc_error([Odbc\Connection $odbc = null])

Returns a six-digit ODBC state, or an empty string if there has been no errors.

# Parameters

`odbc`  

# Return Values

If `odbc` is specified, the last state of that connection is returned, else the last state of any connection is returned.

This function returns meaningful value only if last odbc query failed (i.e. `odbc_exec` returned `false`).

# Changelog

| Version | Description             |
|---------|-------------------------|
| 8.0.0   | `odbc` is now nullable. |

# See Also

`odbc_errormsg`, `odbc_exec`
