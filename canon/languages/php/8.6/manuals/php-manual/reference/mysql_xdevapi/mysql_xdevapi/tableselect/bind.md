<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableselect/bind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableSelect::bind

Bind select query parameters

# Description

    mysql_xdevapi\TableSelect mysql_xdevapi\TableSelect::bind(array $placeholder_values)

Binds a value to a specific placeholder.

# Parameters

`placeholder_values`  
The name of the placeholder, and the value to bind.

# Return Values

A TableSelect object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableSelect::bind` example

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
