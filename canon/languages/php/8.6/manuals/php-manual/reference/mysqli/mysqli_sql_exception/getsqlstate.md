<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli_sql_exception/getsqlstate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli_sql_exception::getSqlState

Returns the SQLSTATE error code

# Description

    string mysqli_sql_exception::getSqlState()

Returns a string containing the SQLSTATE error code for the last error. The error code consists of five characters. The values are specified by ANSI SQL and ODBC. For a list of possible values, see <https://dev.mysql.com/doc/mysql/en/error-handling.html>.

> [!NOTE]
> Note that not all MySQL errors are yet mapped to SQLSTATEs. The value `HY000` (general error) is used for unmapped errors.

# Parameters

# Return Values

Returns a string containing the SQLSTATE error code for the last error. The error code consists of five characters.
