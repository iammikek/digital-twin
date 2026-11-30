<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-num-fields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_num_fields

Get number of fields in result

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_num_fields
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDOStatement::columnCount
>
> </div>

# Description

    int mysql_num_fields(resource $result)

Retrieves the number of fields from a query.

# Parameters

# Return Values

Returns the number of fields in the result set `resource` on success.

# Examples

<div class="example">

<div class="title">

A `mysql_num_fields` example

</div>

```
<?php
$result = mysql_query("SELECT id,email FROM people WHERE id = '42'");
if (!$result) {
    echo 'Could not run query: ' . mysql_error();
    exit;
}

/* returns 2 because id,email === two fields */
echo mysql_num_fields($result);
?>

   
```

</div>

# Notes

> [!NOTE]
> `mysql_numfields`

# See Also

mysql_select_db

mysql_query

mysql_fetch_field

mysql_num_rows
