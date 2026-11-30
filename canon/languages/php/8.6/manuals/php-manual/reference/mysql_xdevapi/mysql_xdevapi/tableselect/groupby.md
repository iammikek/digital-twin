<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableselect/groupby.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableSelect::groupBy

Set select grouping criteria

# Description

    mysql_xdevapi\TableSelect mysql_xdevapi\TableSelect::groupBy(mixed $sort_expr)

Sets a grouping criteria for the result set.

# Parameters

`sort_expr`  
The grouping criteria.

# Return Values

A TableSelect object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableSelect::groupBy` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();
$session->sql("CREATE TABLE addressbook.names(name text, age int)")->execute();
$session->sql("INSERT INTO addressbook.names values ('John', 42), ('Sam', 42)")->execute();
$session->sql("INSERT INTO addressbook.names values ('Suki', 31)")->execute();

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$result = $table->select('count(*) as count', 'age')
  ->groupBy('age')->orderBy('age asc')
  ->execute();

$row = $result->fetchAll();
print_r($row);
?>

   
```

    Array
    (
        [0] => Array
            (
                [count] => 1
                [age] => 31
            )
        [1] => Array
            (
                [count] => 2
                [age] => 42
            )
    )

       

</div>
