<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/table/getschema.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Table::getSchema

Get table schema

# Description

    mysql_xdevapi\Schema mysql_xdevapi\Table::getSchema()

Fetch the schema associated with the table.

# Parameters

# Return Values

A Schema object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Table::getSchema` example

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

var_dump($table->getSchema());
?>

   
```

    object(mysql_xdevapi\Schema)#9 (1) {
      ["name"]=>
      string(11) "addressbook"
    }

       

</div>
