<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/executable/execute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Executable::execute

Execute statement

# Description

    mysql_xdevapi\Result mysql_xdevapi\Executable::execute()

Execute the statement from either a collection operation or a table query; this functionality allows for method chaining.

# Parameters

# Return Values

One of the Result objects, such as Result or SqlStatementResult.

# Examples

<div class="example">

<div class="title">

execute() examples

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$result_sql = $session->sql("CREATE DATABASE addressbook")->execute();

var_dump($result_sql);


$schema     = $session->getSchema("addressbook");
$collection = $schema->createCollection("humans");

$result_collection = $collection->add(
  '{"name": "Jane",
    "jobs": [{"title":"Scientist","Salary":18000}, {"title":"Mother","Salary":0}],
    "hobbies": ["Walking","Making pies"]}');

$result_collection_executed = $result_collection->execute();

var_dump($result_collection);
var_dump($result_collection_executed);
?>

   
```

    object(mysql_xdevapi\SqlStatementResult)#3 (0) {
    }

    object(mysql_xdevapi\CollectionAdd)#5 (0) {
    }

    object(mysql_xdevapi\Result)#7 (0) {
    }

       

</div>
