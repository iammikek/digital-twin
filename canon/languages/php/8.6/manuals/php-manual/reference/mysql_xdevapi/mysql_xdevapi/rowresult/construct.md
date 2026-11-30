<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/rowresult/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RowResult::\_\_construct

RowResult constructor

# Description

private

mysql_xdevapi\RowResult::\_\_construct

Represents the result set obtained from querying the database.

# Parameters

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\RowResult::__construct` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$row = $table->select('name', 'age')->where('age > 18')->execute()->fetchAll();

print_r($row);

   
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
