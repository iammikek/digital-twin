<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/commit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::commit

Commit transaction

# Description

    Object mysql_xdevapi\Session::commit()

Commit the transaction.

# Parameters

# Return Values

An SqlStatementResult object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::commit` example

</div>

```
<?php
$session    = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$collection = $session->getSchema("addressbook")->getCollection("friends");

$session->startTransaction();

$collection->add('{"John":42, "Sam":33}')->execute();
$savepoint = $session->setSavepoint();

$session->commit();
$session->close();

   
```

</div>
