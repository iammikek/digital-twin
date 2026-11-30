<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/rowresult/getcolumncount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RowResult::getColumnsCount

Get column count

# Description

    int mysql_xdevapi\RowResult::getColumnsCount()

Retrieve the column count for columns present in the result set.

# Parameters

# Return Values

The number of columns; 0 if there are none.

# Changelog

| Version | Description                                                |
|---------|------------------------------------------------------------|
| 8.0.14  | Method renamed from getColumnCount() to getColumnsCount(). |

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\RowResult::getColumnsCount` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE addressbook")->execute();
$session->sql("CREATE DATABASE foo")->execute();
$session->sql("CREATE TABLE foo.test_table(x int)")->execute();
$session->sql("INSERT INTO addressbook.names values ('John', 42), ('Sam', 33)")->execute();

$sql = $session->sql("SELECT * from addressbook.names")->execute();

echo $sql->getColumnsCount();

   
```

    2

       

</div>
