<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-autocommit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_autocommit

Toggle autocommit behaviour

# Description

    int odbc_autocommit(Odbc\Connection $odbc, [bool $enable = null])

Toggles autocommit behaviour.

By default, auto-commit is on for a connection. Disabling auto-commit is equivalent with starting a transaction.

# Parameters

`odbc`  

`enable`  
If `enable` is `true`, auto-commit is enabled, if it is `false` auto-commit is disabled. If `null` is passed, this function returns the auto-commit status for `odbc`.

# Return Values

With a `null` `enable` parameter, this function returns auto-commit status for `odbc`. Non-zero is returned if auto-commit is on, 0 if it is off, or `false` if an error occurs.

If `enable` is non-null, this function returns `true` on success and `false` on failure.

# Changelog

| Version | Description               |
|---------|---------------------------|
| 8.3.0   | `enable` is now nullable. |

# See Also

`odbc_commit`, `odbc_rollback`
