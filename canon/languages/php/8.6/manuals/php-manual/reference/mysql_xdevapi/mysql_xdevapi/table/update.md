<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/table/update.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Table::update

Update rows in table

# Description

    mysql_xdevapi\TableUpdate mysql_xdevapi\Table::update()

Updates columns in a table.

# Parameters

# Return Values

A TableUpdate object; use the execute() method to execute the update statement.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Table::update` example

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

$table->update()->set('age',34)->where('name = "Sam"')->limit(1)->execute();
?>

   
```

</div>
