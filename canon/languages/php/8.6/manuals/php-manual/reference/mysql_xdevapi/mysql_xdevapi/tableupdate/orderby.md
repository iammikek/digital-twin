<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableupdate/orderby.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableUpdate::orderby

Set sorting criteria

# Description

    mysql_xdevapi\TableUpdate mysql_xdevapi\TableUpdate::orderby(mixed $orderby_expr, mixed $orderby_exprs)

Sets the sorting criteria.

# Parameters

`orderby_expr`  
The expressions that define the order by criteria. Can be an array with one or more expressions, or a string.

`orderby_exprs`  
Additional sort_expr parameters.

# Return Values

TableUpdate object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableUpdate::orderby` example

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
