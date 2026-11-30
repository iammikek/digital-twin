<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/collection/getsession.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Collection::getSession

Get session object

# Description

    Session mysql_xdevapi\Collection::getSession()

Get a new Session object from the Collection object.

# Parameters

# Return Values

A Session object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Collection::getSession` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();

$schema     = $session->getSchema("addressbook");
$collection = $schema->createCollection("people");

// ...

$newsession = $collection->getSession();

var_dump($session);
var_dump($newsession);
?>

   
```

    object(mysql_xdevapi\Session)#1 (0) {
    }
    object(mysql_xdevapi\Session)#4 (0) {
    }

       

</div>
