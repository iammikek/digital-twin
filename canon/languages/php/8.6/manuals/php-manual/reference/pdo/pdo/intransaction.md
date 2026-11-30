<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdo/intransaction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDO::inTransaction

Checks if inside a transaction

# Description

    bool PDO::inTransaction()

Checks if a transaction is currently active within the driver. This method only works for database drivers that support transactions.

# Parameters

# Return Values

Returns `true` if a transaction is currently active, and `false` if not.
