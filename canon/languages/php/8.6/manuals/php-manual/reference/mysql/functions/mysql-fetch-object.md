<!-- Source: PHP Documentation, php/doc-en, reference/mysql/functions/mysql-fetch-object.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mysql_fetch_object

Fetch a result row as an object

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> mysqli_fetch_object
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
> PDO::FETCH_OBJ
>
> </div>

# Description

    object mysql_fetch_object(resource $result, [string $class_name], [array $params])

Returns an object with properties that correspond to the fetched row and moves the internal data pointer ahead.

# Parameters

`class_name`  
The name of the class to instantiate, set the properties of and return. If not specified, a `stdClass` object is returned.

`params`  
An optional `array` of parameters to pass to the constructor for `class_name` objects.

# Return Values

Returns an `object` with string properties that correspond to the fetched row, or `false` if there are no more rows.

# Examples

<div class="example">

<div class="title">

`mysql_fetch_object` example

</div>

```
<?php
mysql_connect("hostname", "user", "password");
mysql_select_db("mydb");
$result = mysql_query("select * from mytable");
while ($row = mysql_fetch_object($result)) {
    echo $row->user_id;
    echo $row->fullname;
}
mysql_free_result($result);
?>

   
```

</div>

<div class="example">

<div class="title">

`mysql_fetch_object` example

</div>

```
<?php
class foo {
    public $name;
}

mysql_connect("hostname", "user", "password");
mysql_select_db("mydb");

$result = mysql_query("select name from mytable limit 1");
$obj = mysql_fetch_object($result, 'foo');
var_dump($obj);
?>

   
```

</div>

# Notes

> [!NOTE]
> Speed-wise, the function is identical to `mysql_fetch_array`, and almost as quick as `mysql_fetch_row` (the difference is insignificant).

> [!NOTE]
> `mysql_fetch_object` is similar to `mysql_fetch_array`, with one difference - an object is returned, instead of an array. Indirectly, that means that you can only access the data by the field names, and not by their offsets (numbers are illegal property names).

# See Also

mysql_fetch_array

mysql_fetch_assoc

mysql_fetch_row

mysql_data_seek

mysql_query
