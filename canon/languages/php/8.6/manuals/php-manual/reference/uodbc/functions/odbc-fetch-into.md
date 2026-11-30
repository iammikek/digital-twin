<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-fetch-into.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_fetch_into

Fetch one result row into array

# Description

    int odbc_fetch_into(Odbc\Result $statement, array $array, [int $row = null])

Fetch one result row into `array`.

# Parameters

`statement`  
.

`array`  
The result `array` that can be of any type since it will be converted to type array. The array will contain the column values starting at array index 0.

`row`  
The 1-based number of the row to fetch. If omitted or `null`, the next row of the result set is fetched, as `odbc_fetch_row` does. If the driver does not support fetching rows by number, this parameter is ignored.

# Return Values

Returns the number of columns in the result; `false` on error.

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | `row` is now nullable, and its default value changed from `0` to `null`, consistent with `odbc_fetch_row`. |

# Examples

<div class="example">

<div class="title">

`odbc_fetch_into` examples

</div>

```
<?php
$rc = odbc_fetch_into($res_id, $my_array);
?>

    
```

or

```
<?php
$rc = odbc_fetch_into($res_id, $my_array, 2);
?>

    
```

</div>
