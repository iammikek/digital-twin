<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-free-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_free_result

Free result memory

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_free_result
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> Assign the value of
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> null
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> to the PDO object, or
>
> </div>
>
> <div data-wrapper="1" role="alternatives">
>
> PDOStatement::closeCursor
>
> </div>

# Description

    bool mysql_free_result(resource $result)

`mysql_free_result` will free all memory associated with the result identifier `result`.

`mysql_free_result` only needs to be called if you are concerned about how much memory is being used for queries that return large result sets. All associated result memory is automatically freed at the end of the script's execution.

# Parameters

# Return Values

If a non-resource is used for the `result`, an error of level E_WARNING will be emitted. It's worth noting that `mysql_query` only returns a `resource` for SELECT, SHOW, EXPLAIN, and DESCRIBE queries.

# Examples

<div class="example">

<div class="title">

A `mysql_free_result` example

</div>

```
<?php
$result = mysql_query("SELECT id,email FROM people WHERE id = '42'");
if (!$result) {
    echo 'Could not run query: ' . mysql_error();
    exit;
}
/* Use the result, assuming we're done with it afterwards */
$row = mysql_fetch_assoc($result);

/* Now we free up the result and continue on with our script */
mysql_free_result($result);

echo $row['id'];
echo $row['email'];
?>

   
```

</div>

# Notes

> [!NOTE]
> `mysql_freeresult`

# See Also

mysql_query

is_resource
