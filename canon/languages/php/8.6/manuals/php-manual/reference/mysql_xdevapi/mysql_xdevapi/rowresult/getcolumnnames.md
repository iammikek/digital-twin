<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/rowresult/getcolumnnames.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RowResult::getColumnNames

Get all column names

# Description

    array mysql_xdevapi\RowResult::getColumnNames()

Retrieve column names for columns present in the result set.

# Parameters

# Return Values

A numerical array of table columns names, or an empty array if the result set is empty.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\RowResult::getColumnNames` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE addressbook")->execute();
$session->sql("CREATE DATABASE foo")->execute();
$session->sql("CREATE TABLE foo.test_table(x int)")->execute();
$session->sql("INSERT INTO addressbook.names values ('John', 42), ('Sam', 33)")->execute();

$sql = $session->sql("SELECT * from addressbook.names")->execute();

$colnames = $sql->getColumnNames();
  
print_r($colnames);

   
```

    Array
    (
        [0] => name
        [1] => age
    )

       

</div>
