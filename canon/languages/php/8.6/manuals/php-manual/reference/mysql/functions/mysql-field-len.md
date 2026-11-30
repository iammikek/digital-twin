<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-field-len.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_field_len

Returns the length of the specified field

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_fetch_field_direct
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> \[length\]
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
> \[len\]
>
> </div>

# Description

    int mysql_field_len(resource $result, int $field_offset)

`mysql_field_len` returns the length of the specified field.

# Parameters

# Return Values

The length of the specified field index on success.

# Examples

<div class="example">

<div class="title">

`mysql_field_len` example

</div>

```
<?php
$result = mysql_query("SELECT id,email FROM people WHERE id = '42'");
if (!$result) {
    echo 'Could not run query: ' . mysql_error();
    exit;
}

// Will get the length of the id field as specified in the database
// schema.
$length = mysql_field_len($result, 0);
echo $length;
?>

   
```

</div>

# Notes

> [!NOTE]
> `mysql_fieldlen`

# See Also

mysql_fetch_lengths

strlen
