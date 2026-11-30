<!-- Source: PHP Documentation, php/doc-en, reference/mysqli/mysqli/commit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysqli::commit

mysqli_commit

Commits the current transaction

# Description

    bool mysqli::commit([int $flags = 0], [string $name = null])

    bool mysqli_commit(mysqli $mysql, [int $flags = 0], [string $name = null])

Commits the current transaction for the database connection.

# Parameters

`flags`  
A bitmask of `MYSQLI_TRANS_COR_*` constants.

`name`  
If provided then `COMMIT/*name*/` is executed.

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

`mysqli_autocommit`, `mysqli_begin_transaction`, `mysqli_rollback`, `mysqli_savepoint`
