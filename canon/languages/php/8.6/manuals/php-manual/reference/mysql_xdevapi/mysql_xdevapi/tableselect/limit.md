<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableselect/limit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableSelect::limit

Limit selected rows

# Description

    mysql_xdevapi\TableSelect mysql_xdevapi\TableSelect::limit(int $rows)

Sets the maximum number of records or documents to return.

# Parameters

`rows`  
The maximum number of records or documents.

# Return Values

A TableSelect object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableSelect::limit` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$result = $table->select('name', 'age')
  ->limit(1)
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
