<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableselect/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableSelect::\_\_construct

TableSelect constructor

# Description

private

mysql_xdevapi\TableSelect::\_\_construct

An object returned by the select() method; use execute() to execute the query.

# Parameters

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableSelect::__construct` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();
$session->sql("CREATE TABLE addressbook.names(name text, age int)")->execute();
$session->sql("INSERT INTO addressbook.names values ('John', 42), ('Sam', 33)")->execute();

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$result = $table->select('name','age')
  ->where('name like :name and age > :age')
  ->bind(['name' => 'John', 'age' => 42])
  ->orderBy('age desc')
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
