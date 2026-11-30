<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/table/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Table::\_\_construct

Table constructor

# Description

private

mysql_xdevapi\Table::\_\_construct

Construct a table object.

# Parameters

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Table::__construct` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");
?>

   
```

</div>
