<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-result-all.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_result_all

Print result as HTML table

# Description

    int odbc_result_all(Odbc\Result $statement, [string $format = ""])

Prints all rows from a result object produced by `odbc_exec`. The result is printed in HTML table format. The data is *not* escaped.

This function is not supposed to be used in production environments; it is merely meant for development purposes, to get a result set quickly rendered.

# Parameters

`statement`  
.

`format`  
Additional overall table formatting.

# Return Values

Returns the number of rows in the result or `false` on error.

# Changelog

| Version | Description                        |
|---------|------------------------------------|
| 8.1.0   | This function has been deprecated. |
