<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/rowresult/fetchall.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RowResult::fetchAll

Get all rows from result

# Description

    array mysql_xdevapi\RowResult::fetchAll()

Fetch all the rows from the result set.

# Parameters

# Return Values

A numerical array with all results from the query; each result is an associative array. An empty array is returned if no rows are present.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\RowResult::fetchAll` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();
$session->sql("CREATE TABLE addressbook.names(name text, age int)")->execute();
$session->sql("INSERT INTO addressbook.names values ('John', 42), ('Sam', 33)")->execute();

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$row = $table->select('name', 'age')->execute()->fetchAll();

print_r($row);

   
```

    Array
    (
        [0] => Array
            (
                [name] => John
                [age] => 42
            )
        [1] => Array
            (
                [name] => Sam
                [age] => 33
            )
    )

       

</div>
