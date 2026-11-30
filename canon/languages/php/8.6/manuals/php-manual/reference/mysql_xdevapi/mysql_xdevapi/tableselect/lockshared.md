<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/tableselect/lockshared.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

TableSelect::lockShared

Execute SHARED LOCK

# Description

    mysql_xdevapi\TableSelect mysql_xdevapi\TableSelect::lockShared([int $lock_waiting_option])

Execute a read operation with SHARED LOCK. Only one lock can be active at a time.

# Parameters

`lock_waiting_option`  
The optional waiting option that defaults to `MYSQLX_LOCK_DEFAULT`. Valid values are:

- `MYSQLX_LOCK_DEFAULT`

- `MYSQLX_LOCK_NOWAIT`

- `MYSQLX_LOCK_SKIP_LOCKED`

# Return Values

A TableSelect object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\TableSelect::lockShared` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$session->startTransaction();

$result = $table->select('name', 'age')
  ->lockShared(MYSQLX_LOCK_NOWAIT)
  ->execute();

$session->commit();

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
        [1] => Array
            (
                [name] => Sam
                [age] => 42
            )
    )

       

</div>
