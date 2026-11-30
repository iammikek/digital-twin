<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-field-table.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_field_table

Get name of the table the specified field is in

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_fetch_field_direct
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> \[table\] or \[orgtable\]
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDOStatement::getColumnMeta
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> \[table\]
>
> </div>

# Description

    string mysql_field_table(resource $result, int $field_offset)

Returns the name of the table that the specified field is in.

# Parameters

# Return Values

The name of the table on success.

# Examples

<div class="example">

<div class="title">

A `mysql_field_table` example

</div>

```
<?php

$query = "SELECT account.*, country.* FROM account, country WHERE country.name = 'Portugal' AND account.country_id = country.id";

// get the result from the DB
$result = mysql_query($query);

// Lists the table name and then the field name
for ($i = 0; $i < mysql_num_fields($result); ++$i) {
    $table = mysql_field_table($result, $i);
    $field = mysql_field_name($result, $i);

    echo  "$table: $field\n";
}

?>

   
```

</div>

# Notes

> [!NOTE]
> `mysql_fieldtable`

# See Also

mysql_list_tables
