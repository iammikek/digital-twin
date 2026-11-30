<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-fetch-row.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_fetch_row

Get a result row as an enumerated array

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_fetch_row
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDOStatement::fetch
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> with
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> mode
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> as
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDO::FETCH_NUM
>
> </div>

# Description

    array mysql_fetch_row(resource $result)

Returns a numerical array that corresponds to the fetched row and moves the internal data pointer ahead.

# Parameters

# Return Values

Returns an numerical array of strings that corresponds to the fetched row, or `false` if there are no more rows.

`mysql_fetch_row` fetches one row of data from the result associated with the specified result identifier. The row is returned as an array. Each result column is stored in an array offset, starting at offset 0.

# Examples

<div class="example">

<div class="title">

Fetching one row with `mysql_fetch_row`

</div>

```
<?php
$result = mysql_query("SELECT id,email FROM people WHERE id = '42'");
if (!$result) {
    echo 'Could not run query: ' . mysql_error();
    exit;
}
$row = mysql_fetch_row($result);

echo $row[0]; // 42
echo $row[1]; // the email value
?>

   
```

</div>

# Notes

# See Also

mysql_fetch_array

mysql_fetch_assoc

mysql_fetch_object

mysql_data_seek

mysql_fetch_lengths

mysql_result
