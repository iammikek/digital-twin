<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/sqlstatementresult/fetchone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SqlStatementResult::fetchOne

Get single row

# Description

    array mysql_xdevapi\SqlStatementResult::fetchOne()

Fetch one row from the result set.

# Parameters

# Return Values

The result, as an associative array. In case there is not any result, null will be returned.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\SqlStatementResult::fetchOne` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$session->sql("DROP DATABASE IF EXISTS dbtest")->execute();
$session->sql("CREATE DATABASE dbtest")->execute();
$session->sql("CREATE TABLE dbtest.workers(name text, age int, job text)")->execute();
$session->sql("INSERT INTO dbtest.workers values ('John', 42, 'bricklayer'), ('Sam', 33, 'carpenter')")->execute();

$schema = $session->getSchema("dbtest");
$table  = $schema->getTable("workers");

$rows = $session->sql("SELECT * FROM dbtest.workers")->execute()->fetchOne();

print_r($rows);
?>

   
```

    Array
    (
        [name] => John
        [age] => 42
        [job] => bricklayer
    )

       

</div>
