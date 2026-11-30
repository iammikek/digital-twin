<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableselect/offset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableSelect::offset

Set limit offset

# Description

    mysql_xdevapi\TableSelect mysql_xdevapi\TableSelect::offset(int $position)

Skip given number of rows in result.

# Parameters

`position`  
The limit offset.

# Return Values

A TableSelect object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableSelect::offset` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();
$session->sql("CREATE TABLE addressbook.names(name text, age int)")->execute();
$session->sql("INSERT INTO addressbook.names values ('John', 42), ('Sam', 42)")->execute();

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$result = $table->select('name', 'age')
  ->limit(1)
  ->offset(1)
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
    )

       

</div>
