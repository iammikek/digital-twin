<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableupdate/bind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableUpdate::bind

Bind update query parameters

# Description

    mysql_xdevapi\TableUpdate mysql_xdevapi\TableUpdate::bind(array $placeholder_values)

Binds a value to a specific placeholder.

# Parameters

`placeholder_values`  
The name of the placeholder, and the value to bind, defined as a JSON array.

# Return Values

A TableUpdate object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableUpdate::bind` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$table->update()
  ->set('status', 'admin')
  ->where('name = :name and age > :age')
  ->bind(['name' => 'Bernie', 'age' => 2000])
  ->execute();

?>

   
```

</div>
