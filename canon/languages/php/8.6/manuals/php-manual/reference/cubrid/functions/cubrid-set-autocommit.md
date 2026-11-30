<!-- Source: PHP Documentation, php/doc-en, reference/cubrid/functions/cubrid-set-autocommit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

cubrid_set_autocommit

Set autocommit mode of the connection

# Description

    bool cubrid_set_autocommit(resource $conn_identifier, bool $mode)

The `cubrid_set_autocommit` function is used to set the CUBRID database auto-commit mode of the current database connection.

In CUBRID PHP, auto-commit mode is disabled by default for transaction management. When auto-commit mode is turned from off to on, any pending work is automatically committed.

# Parameters

`conn_identifier`  
Connection identifier.

`mode`  
Auto-commit mode. The following constants can be used:

CUBRID_AUTOCOMMIT_FALSE

CUBRID_AUTOCOMMIT_TRUE

# Return Values

# See Also

cubrid_get_autocommit

cubrid_commit
