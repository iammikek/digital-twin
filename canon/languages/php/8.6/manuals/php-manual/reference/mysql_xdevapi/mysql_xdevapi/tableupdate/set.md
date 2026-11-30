<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableupdate/set.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableUpdate::set

Add field to be updated

# Description

    mysql_xdevapi\TableUpdate mysql_xdevapi\TableUpdate::set(string $table_field, string $expression_or_literal)

Updates the column value on records in a table.

# Parameters

`table_field`  
The column name to be updated.

`expression_or_literal`  
The value to be set on the specified column.

# Return Values

TableUpdate object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableUpdate::set` example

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
