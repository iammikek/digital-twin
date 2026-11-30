<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/table/getname.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Table::getName

Get table name

# Description

    string mysql_xdevapi\Table::getName()

Returns the name of this database object.

# Parameters

# Return Values

The name of this database object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Table::getName` example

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

var_dump($table->getName());
?>

   
```

    string(5) "names"

       

</div>
