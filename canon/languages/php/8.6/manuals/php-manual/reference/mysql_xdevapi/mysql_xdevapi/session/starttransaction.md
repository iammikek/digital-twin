<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/starttransaction.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::startTransaction

Start transaction

# Description

    void mysql_xdevapi\Session::startTransaction()

Start a new transaction.

# Parameters

# Return Values

An SqlStatementResult object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::startTransaction` example

</div>

```
<?php
$session    = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$collection = $session->getSchema("addressbook")->getCollection("friends");

$session->startTransaction();
$collection->add( '{"test1":1, "test2":2}' )->execute();

$savepoint = $session->setSavepoint();

$collection->add( '{"test3":3, "test4":4}' )->execute();

$session->releaseSavepoint($savepoint);
$session->rollback();
?>

   
```

</div>
