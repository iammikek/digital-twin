<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/table/delete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Table::delete

Delete rows from table

# Description

    mysql_xdevapi\TableDelete mysql_xdevapi\Table::delete()

Deletes rows from a table.

# Parameters

# Return Values

A TableDelete object; use the execute() method to execute the delete query.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Table::delete` example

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

$table->delete()->where("name = :name")->orderby("age DESC")->limit(1)->bind(['name' => 'John'])->execute();
?>

   
```

</div>
