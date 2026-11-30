<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/rollbackto.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::rollbackTo

Rollback transaction to savepoint

# Description

    void mysql_xdevapi\Session::rollbackTo(string $name)

Rollback the transaction back to the savepoint.

# Parameters

`name`  
Name of the savepoint to rollback to; case-insensitive.

# Return Values

An SqlStatementResult object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::rollbackTo` example

</div>

```
<?php
$session    = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$collection = $session->getSchema("addressbook")->getCollection("names");

$session->startTransaction();
$collection->add( '{"test1":1, "test2":2}' )->execute();

$savepoint1 = $session->setSavepoint();

$collection->add( '{"test3":3, "test4":4}' )->execute();

$savepoint2 = $session->setSavepoint();

$session->rollbackTo($savepoint1);
?>

   
```

</div>
