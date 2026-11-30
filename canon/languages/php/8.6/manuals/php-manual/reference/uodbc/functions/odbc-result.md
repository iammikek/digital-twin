<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_result

Get result data

# Description

    string odbc_result(Odbc\Result $statement, string $field)

Get result data

# Parameters

`statement`  
.

`field`  
The field name being retrieved. It can either be an integer containing the column number of the field you want; or it can be a string containing the name of the field.

# Return Values

Returns the string contents of the field, `false` on error, `null` for NULL data, or `true` for binary data.

# Changelog

| Version | Description |
|---------|-------------|

# Examples

The first call to `odbc_result` returns the value of the third field in the current record of the query result. The second function call to `odbc_result` returns the value of the field whose field name is "val" in the current record of the query result. An error occurs if a column number parameter for a field is less than one or exceeds the number of columns (or fields) in the current record. Similarly, an error occurs if a field with a name that is not one of the fieldnames of the table(s) that is(are) being queried.

<div class="example">

<div class="title">

`odbc_result` examples

</div>

```
<?php
$item_3   = odbc_result($Query_ID, 3);
$item_val = odbc_result($Query_ID, "val");
?>

    
```

</div>

# Notes

Field indices start from 1. Regarding the way binary or long column data is returned refer to `odbc_binmode` and `odbc_longreadlen`.
