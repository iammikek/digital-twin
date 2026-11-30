<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/rollback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::rollback

mysqli_rollback

Rolls back current transaction

# Description

    bool mysqli::rollback([int $flags = 0], [string $name = null])

    bool mysqli_rollback(mysqli $mysql, [int $flags = 0], [string $name = null])

Rolls back the current transaction for the database.

# Parameters

`flags`  
A bitmask of `MYSQLI_TRANS_COR_*` constants.

`name`  
If provided then `ROLLBACK/*name*/` is executed.

# Return Values

# Errors/Exceptions

# Changelog

| Version | Description             |
|---------|-------------------------|
| 8.0.0   | `name` is now nullable. |

# Examples

See the [mysqli::begin_transaction example](#mysqli.begin-transaction.example.basic).

# Notes

> [!NOTE]
> This function does not work with non transactional table types (like MyISAM or ISAM).

# See Also

`mysqli_begin_transaction`, `mysqli_commit`, `mysqli_autocommit`, `mysqli_release_savepoint`
