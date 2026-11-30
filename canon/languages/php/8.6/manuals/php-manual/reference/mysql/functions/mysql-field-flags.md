<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-field-flags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_field_flags

Get the flags associated with the specified field in a result

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_fetch_field_direct
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> \[flags\]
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
> \[flags\]
>
> </div>

# Description

    string mysql_field_flags(resource $result, int $field_offset)

`mysql_field_flags` returns the field flags of the specified field. The flags are reported as a single word per flag separated by a single space, so that you can split the returned value using `explode`.

# Parameters

# Return Values

Returns a string of flags associated with the result.

The following flags are reported, if your version of MySQL is current enough to support them: `"not_null"`, `"primary_key"`, `"unique_key"`, `"multiple_key"`, `"blob"`, `"unsigned"`, `"zerofill"`, `"binary"`, `"enum"`, `"auto_increment"` and `"timestamp"`.

# Examples

<div class="example">

<div class="title">

A `mysql_field_flags` example

</div>

```
<?php
$result = mysql_query("SELECT id,email FROM people WHERE id = '42'");
if (!$result) {
    echo 'Could not run query: ' . mysql_error();
    exit;
}
$flags = mysql_field_flags($result, 0);

echo $flags;
print_r(explode(' ', $flags));
?>

   
```

    not_null primary_key auto_increment
    Array
    (
        [0] => not_null
        [1] => primary_key
        [2] => auto_increment
    )

       

</div>

# Notes

> [!NOTE]
> `mysql_fieldflags`

# See Also

mysql_field_type

mysql_field_len
