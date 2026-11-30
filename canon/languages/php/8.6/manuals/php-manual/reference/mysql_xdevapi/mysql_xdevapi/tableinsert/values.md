<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableinsert/values.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableInsert::values

Add insert row values

# Description

    mysql_xdevapi\TableInsert mysql_xdevapi\TableInsert::values(array $row_values)

Set the values to be inserted.

# Parameters

`row_values`  
Values (an array) of columns to insert.

# Return Values

A TableInsert object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableInsert::values` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();
$session->sql("CREATE TABLE addressbook.names(name text, age int)")->execute();
$session->sql("INSERT INTO addressbook.names values ('John', 42), ('Sam', 33)")->execute();

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$table
  ->insert("name", "age")
  ->values(["Suzanne", 31],["Julie", 43])
  ->execute();
?>

   
```

</div>
