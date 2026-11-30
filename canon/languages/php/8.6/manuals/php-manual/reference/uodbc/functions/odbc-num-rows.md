<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-num-rows.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_num_rows

Number of rows in a result

# Description

    int odbc_num_rows(Odbc\Result $statement)

Gets the number of rows in a result. For INSERT, UPDATE and DELETE statements `odbc_num_rows` returns the number of rows affected. For a SELECT clause this *can* be the number of rows available.

# Parameters

`statement`  
returned by `odbc_exec`.

# Return Values

Returns the number of rows in an ODBC result. This function will return -1 on error.

# Changelog

| Version | Description |
|---------|-------------|

# Notes

> [!NOTE]
> Using `odbc_num_rows` to determine the number of rows available after a SELECT will return -1 with many drivers.
