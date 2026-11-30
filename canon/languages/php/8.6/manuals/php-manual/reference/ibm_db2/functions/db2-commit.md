<!-- Source: PHP Documentation, php/doc-en, reference/ibm_db2/functions/db2-commit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

db2_commit

Commits a transaction

# Description

    bool db2_commit(resource $connection)

Commits an in-progress transaction on the specified connection resource and begins a new transaction. PHP applications normally default to AUTOCOMMIT mode, so `db2_commit` is not necessary unless AUTOCOMMIT has been turned off for the connection resource.

# Parameters

`connection`  
A valid database connection resource variable as returned from `db2_connect` or `db2_pconnect`.

# Return Values

# See Also

db2_autocommit

db2_rollback
