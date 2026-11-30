<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-get-autocommit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_get_autocommit

Get auto-commit mode of the connection

# Description

    bool cubrid_get_autocommit(resource $conn_identifier)

The `cubrid_get_autocommit` function is used to get the status of CUBRID database connection auto-commit mode.

For CUBRID 8.4.0, auto-commit mode is disabled by default for transaction management.

For CUBRID 8.4.1, auto-commit mode is enabled by default for transaction management.

# Parameters

`conn_identifier`  
Connection identifier.

# Return Values

`true`, when auto-commit is on.

`false`, when auto-commit is off.

`null` on error.

# See Also

cubrid_set_autocommit

cubrid_commit
