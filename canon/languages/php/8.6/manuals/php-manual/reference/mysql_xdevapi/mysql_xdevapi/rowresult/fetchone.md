<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/rowresult/fetchone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RowResult::fetchOne

Get row from result

# Description

    array mysql_xdevapi\RowResult::fetchOne()

Fetch one result from the result set.

# Parameters

# Return Values

The result, as an associative array or `null` if no results are present.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\RowResult::fetchOne` example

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

$row = $table->select('name', 'age')->where('age < 40')->execute()->fetchOne();

print_r($row);

   
```

    Array
    (
        [name] => Sam
        [age] => 33
    )

       

</div>
