<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/rollback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::rollback

Rollback transaction

# Description

    void mysql_xdevapi\Session::rollback()

Rollback the transaction.

# Parameters

# Return Values

An SqlStatementResult object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::rollback` example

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
