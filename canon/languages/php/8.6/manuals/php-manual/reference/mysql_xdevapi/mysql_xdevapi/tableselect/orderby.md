<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableselect/orderby.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableSelect::orderby

Set select sort criteria

# Description

    mysql_xdevapi\TableSelect mysql_xdevapi\TableSelect::orderby(mixed $sort_expr, mixed $sort_exprs)

Sets the order by criteria.

# Parameters

`sort_expr`  
The expressions that define the order by criteria. Can be an array with one or more expressions, or a string.

`sort_exprs`  
Additional sort_expr parameters.

# Return Values

A TableSelect object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableSelect::orderBy` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$result = $table->select('name', 'age')
  ->orderBy('name desc')
  ->execute();

$row = $result->fetchAll();
print_r($row);
?>

   
```

    Array
    (
        [0] => Array
            (
                [name] => Sam
                [age] => 42
            )
        [1] => Array
            (
                [name] => John
                [age] => 42
            )
    )

       

</div>
