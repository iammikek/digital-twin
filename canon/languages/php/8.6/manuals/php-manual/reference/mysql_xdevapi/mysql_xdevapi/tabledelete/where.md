<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tabledelete/where.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableDelete::where

Set delete search condition

# Description

    mysql_xdevapi\TableDelete mysql_xdevapi\TableDelete::where(string $where_expr)

Sets the search condition to filter.

# Parameters

`where_expr`  
Define the search condition to filter documents or records.

# Return Values

TableDelete object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableDelete::where` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$table->delete()
  ->where("id = :id")
  ->bind(['id' => 42])
  ->limit(1)
  ->execute();

?>

   
```

</div>
