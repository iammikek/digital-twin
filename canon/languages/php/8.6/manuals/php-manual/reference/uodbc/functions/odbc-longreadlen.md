<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-longreadlen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_longreadlen

Handling of LONG columns

# Description

    true odbc_longreadlen(Odbc\Result $statement, int $length)

Controls handling of `LONG`, `LONGVARCHAR` and `LONGVARBINARY` columns. The default length can be set using the [uodbc.defaultlrl](#ini.uodbc.defaultlrl) `php.ini` directive.

# Parameters

`statement`  
.

`length`  
The number of bytes returned to PHP is controlled by the parameter length. If it is set to `0`, long column data is passed through to the client (i.e. printed) when retrieved with `odbc_result`.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Notes

> [!NOTE]
> Handling of `LONGVARBINARY` columns is also affected by `odbc_binmode`.
