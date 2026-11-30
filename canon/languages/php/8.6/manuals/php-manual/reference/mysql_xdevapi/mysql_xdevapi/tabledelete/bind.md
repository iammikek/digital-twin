<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tabledelete/bind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableDelete::bind

Bind delete query parameters

# Description

    mysql_xdevapi\TableDelete mysql_xdevapi\TableDelete::bind(array $placeholder_values)

Binds a value to a specific placeholder.

# Parameters

`placeholder_values`  
The name of the placeholder and the value to bind.

# Return Values

A TableDelete object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableDelete::bind` example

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
