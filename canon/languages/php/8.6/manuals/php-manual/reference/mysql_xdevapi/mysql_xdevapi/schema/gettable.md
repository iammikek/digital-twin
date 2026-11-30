<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/schema/gettable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Schema::getTable

Get schema table

# Description

    mysql_xdevapi\Table mysql_xdevapi\Schema::getTable(string $name)

Fetch a Table object for the provided table in the schema.

# Parameters

`name`  
Name of the table.

# Return Values

A Table object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Schema::getTable` example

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

$row = $table->select('name', 'age')->execute()->fetchAll();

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
        [1] => Array
            (
                [name] => Sam
                [age] => 33
            )
    )

       

</div>
