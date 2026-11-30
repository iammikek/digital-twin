<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-fetch-lengths.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_fetch_lengths

Get the length of each output in a result

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_fetch_lengths
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDOStatement::getColumnMeta
>
> </div>

# Description

    array mysql_fetch_lengths(resource $result)

Returns an array that corresponds to the lengths of each field in the last row fetched by MySQL.

`mysql_fetch_lengths` stores the lengths of each result column in the last row returned by `mysql_fetch_row`, `mysql_fetch_assoc`, `mysql_fetch_array`, and `mysql_fetch_object` in an array, starting at offset 0.

# Parameters

# Return Values

An `array` of lengths on success.

# Examples

<div class="example">

<div class="title">

A `mysql_fetch_lengths` example

</div>

```
<?php
$result = mysql_query("SELECT id,email FROM people WHERE id = '42'");
if (!$result) {
    echo 'Could not run query: ' . mysql_error();
    exit;
}
$row     = mysql_fetch_assoc($result);
$lengths = mysql_fetch_lengths($result);

print_r($row);
print_r($lengths);
?>

   
```

    Array
    (
        [id] => 42
        [email] => user@example.com
    )
    Array
    (
        [0] => 2
        [1] => 16
    )

       

</div>

# See Also

mysql_field_len

mysql_fetch_row

strlen
