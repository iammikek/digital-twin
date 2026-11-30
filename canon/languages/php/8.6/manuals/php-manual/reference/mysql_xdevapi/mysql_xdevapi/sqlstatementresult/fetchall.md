<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/sqlstatementresult/fetchall.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SqlStatementResult::fetchAll

Get all rows from result

# Description

    array mysql_xdevapi\SqlStatementResult::fetchAll()

Fetch all the rows from the result set.

# Parameters

# Return Values

A numerical array with all results from the query; each result is an associative array. An empty array is returned if no rows are present.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\SqlStatementResult::fetchAll` example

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

$rows = $session->sql("SELECT * FROM dbtest.workers")->execute()->fetchAll();

print_r($rows);
?>


   
```

    Array
    (
        [0] => Array
            (
                [name] => John
                [age] => 42
            )
        [1] => Array
            (
                [name] => Sam
                [age] => 33
            )
    )

       

</div>
