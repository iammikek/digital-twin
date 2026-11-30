<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/setsavepoint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::setSavepoint

Create savepoint

# Description

    string mysql_xdevapi\Session::setSavepoint([string $name])

Create a new savepoint for the transaction.

# Parameters

`name`  
The name of the savepoint. The name is auto-generated if the optional `name` parameter is not defined as 'SAVEPOINT1', 'SAVEPOINT2', and so on.

# Return Values

The name of the save point.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::setSavepoint` example

</div>

```
<?php
$session    = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$collection = $session->getSchema("addressbook")->getCollection("names");

$session->startTransaction();
$collection->add( '{"test1":1, "test2":2}' )->execute();

$savepoint = $session->setSavepoint();

$collection->add( '{"test3":3, "test4":4}' )->execute();

$session->releaseSavepoint($savepoint);
$session->rollback();
?>

   
```

</div>
