<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableselect/where.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableSelect::where

Set select search condition

# Description

    mysql_xdevapi\TableSelect mysql_xdevapi\TableSelect::where(string $where_expr)

Sets the search condition to filter.

# Parameters

`where_expr`  
Define the search condition to filter documents or records.

# Return Values

A TableSelect object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableSelect::where` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$result = $table->select('name','age')
  ->where('name like :name and age > :age')
  ->bind(['name' => 'John', 'age' => 42])
  ->execute();

$row = $result->fetchAll();
print_r($row);
?>

   
```

    Array
    (
        [0] => Array
            (
                [name] => John
                [age] => 42
            )
    )

       

</div>
