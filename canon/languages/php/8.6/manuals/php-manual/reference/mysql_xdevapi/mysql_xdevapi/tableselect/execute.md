<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableselect/execute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableSelect::execute

Execute select statement

# Description

    mysql_xdevapi\RowResult mysql_xdevapi\TableSelect::execute()

Execute the select statement by chaining it with the execute() method.

# Parameters

# Return Values

A RowResult object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableSelect::execute` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$result = $table->select('name','age')
  ->where('name like :name and age > :age')
  ->bind(['name' => 'John', 'age' => 42])
  ->orderBy('age desc')
  ->execute();

$row = $result->fetchAll();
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
