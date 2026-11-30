<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/table/getsession.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Table::getSession

Get table session

# Description

    mysql_xdevapi\Session mysql_xdevapi\Table::getSession()

Get session associated with the table.

# Parameters

# Return Values

A Session object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Table::getSession` example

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

var_dump($table->getSession());
?>

   
```

    object(mysql_xdevapi\Session)#9 (0) {
    }

       

</div>
