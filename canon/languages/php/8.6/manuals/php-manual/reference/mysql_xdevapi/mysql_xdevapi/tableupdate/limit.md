<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableupdate/limit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableUpdate::limit

Limit update row count

# Description

    mysql_xdevapi\TableUpdate mysql_xdevapi\TableUpdate::limit(int $rows)

Set the maximum number of records or documents update.

# Parameters

`rows`  
The maximum number of records or documents to update.

# Return Values

A TableUpdate object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableUpdate::limit` example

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
