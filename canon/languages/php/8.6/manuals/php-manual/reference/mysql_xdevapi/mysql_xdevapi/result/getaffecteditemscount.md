<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/result/getaffecteditemscount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Result::getAffectedItemsCount

Get affected row count

# Description

    int mysql_xdevapi\Result::getAffectedItemsCount()

Get the number of affected rows by the previous operation.

# Parameters

# Return Values

The number (as an integer) of affected rows.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Result::getAffectedItemsCount` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();

$schema = $session->getSchema("addressbook");
$create = $schema->createCollection("people");

$collection = $schema->getCollection("people");

$result = $collection->add('{"name": "Wilma", "age": 23, "job": "Teacher"}')->execute();

var_dump( $res->getAffectedItemsCount() );
?>

   
```

    int(1)

       

</div>
