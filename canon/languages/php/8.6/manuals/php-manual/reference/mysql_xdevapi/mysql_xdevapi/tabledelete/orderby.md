<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tabledelete/orderby.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableDelete::orderby

Set delete sort criteria

# Description

    mysql_xdevapi\TableDelete mysql_xdevapi\TableDelete::orderby(string $orderby_expr)

Set the order options for a result set.

# Parameters

`orderby_expr`  
The sort definition.

# Return Values

A TableDelete object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableDelete::orderBy` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$table->delete()
  ->where("age = :age")
  ->bind(['age' => 42])
  ->orderby("name DESC")
  ->limit(1)
  ->execute();

?>

   
```

</div>
