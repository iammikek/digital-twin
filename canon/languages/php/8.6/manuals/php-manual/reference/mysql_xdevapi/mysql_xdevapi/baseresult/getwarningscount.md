<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/baseresult/getwarningscount.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

BaseResult::getWarningsCount

Fetch warning count from last operation

# Description

    int mysql_xdevapi\BaseResult::getWarningsCount()

Returns the number of warnings raised by the last operation. Specifically, these warnings are raised by the MySQL server.

# Parameters

# Return Values

The number of warnings from the last operation.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\RowResult::getWarningsCount` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS foo")->execute();
$session->sql("CREATE DATABASE foo")->execute();
$session->sql("CREATE TABLE foo.test_table(x int)")->execute();

$schema = $session->getSchema("foo");
$table  = $schema->getTable("test_table");

$table->insert(['x'])->values([1])->values([2])->execute();

$res = $table->select(['x/0 as bad_x'])->execute();

echo $res->getWarningsCount();
?>

   
```

    2

       

</div>
