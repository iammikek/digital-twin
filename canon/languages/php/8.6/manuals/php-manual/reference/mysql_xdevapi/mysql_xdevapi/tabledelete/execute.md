<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tabledelete/execute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableDelete::execute

Execute delete query

# Description

    mysql_xdevapi\Result mysql_xdevapi\TableDelete::execute()

Execute the delete query.

# Parameters

# Return Values

A Result object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableDelete::execute` example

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

$table->delete()
  ->where("name = :name")
  ->bind(['name' => 'John'])
  ->orderby("age DESC")
  ->limit(1)
  ->execute();

?>

   
```

</div>
