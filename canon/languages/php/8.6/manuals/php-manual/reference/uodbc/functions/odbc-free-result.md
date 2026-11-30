<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-free-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_free_result

Free objects associated with a result

# Description

    true odbc_free_result(Odbc\Result $statement)

Free objects associated with a result.

`odbc_free_result` only needs to be called if you are worried about using too much memory while your script is running. All result memory will automatically be freed when the script is finished.

# Parameters

`statement`  
.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Notes

> [!NOTE]
> If auto-commit is disabled (see `odbc_autocommit`) and you call `odbc_free_result` before committing, all pending transactions are rolled back.
