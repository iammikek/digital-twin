<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableupdate/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableUpdate::\_\_construct

TableUpdate constructor

# Description

private

mysql_xdevapi\TableUpdate::\_\_construct

Initiated by using the update() method.

# Parameters

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableUpdate::__construct` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$res = $table->update()
  ->set('level', 3)
  ->where('age > 15 and age < 22')
  ->limit(4)
  ->orderby(['age asc','name desc'])
  ->execute();

?>

   
```

</div>
