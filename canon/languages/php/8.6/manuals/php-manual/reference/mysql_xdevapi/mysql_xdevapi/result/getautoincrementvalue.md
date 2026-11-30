<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/result/getautoincrementvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Result::getAutoIncrementValue

Get autoincremented value

# Description

    int mysql_xdevapi\Result::getAutoIncrementValue()

Get the last AUTO_INCREMENT value (last insert id).

# Parameters

# Return Values

The last AUTO_INCREMENT value.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Result::getAutoIncrementValue` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();
$session->sql("
  CREATE TABLE addressbook.names
    (id INT NOT NULL AUTO_INCREMENT, name VARCHAR(30), age INT, PRIMARY KEY (id))
  ")->execute();

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$result = $table->insert("name", "age")->values(["Suzanne", 31],["Julie", 43])->execute();
$result = $table->insert("name", "age")->values(["Suki", 34])->execute();

$ai = $result->getAutoIncrementValue();
var_dump($ai);
?>

   
```

    int(3)

       

</div>
