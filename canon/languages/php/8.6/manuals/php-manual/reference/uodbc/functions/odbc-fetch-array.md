<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-fetch-array.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_fetch_array

Fetch a result row as an associative array

# Description

    array odbc_fetch_array(Odbc\Result $statement, [int $row = null])

Fetch an associative `array` from an ODBC query.

# Parameters

`statement`  
from `odbc_exec`.

`row`  
The 1-based number of the row to retrieve. If omitted or `null`, the next row of the result set is fetched, as `odbc_fetch_row` does. If the driver does not support fetching rows by number, this parameter is ignored.

# Return Values

Returns an array that corresponds to the fetched row, or `false` if there are no more rows.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | `row` is now nullable, and its default value changed from `-1` to `null`, consistent with `odbc_fetch_row`. |

# See Also

`odbc_fetch_row`, `odbc_fetch_object`, `odbc_num_rows`
