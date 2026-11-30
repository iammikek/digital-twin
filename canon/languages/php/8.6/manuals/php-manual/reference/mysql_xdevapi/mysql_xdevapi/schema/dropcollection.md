<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/schema/dropcollection.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Schema::dropCollection

Drop collection from schema

# Description

    bool mysql_xdevapi\Schema::dropCollection(string $collection_name)

# Parameters

`collection_name`  

# Return Values

# Examples

<div class="example">

<div class="title">

mysql_xdevapi\Schema::dropCollection example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS food")->execute();
$session->sql("CREATE DATABASE food")->execute();
$session->sql("CREATE TABLE food.fruit(name text, rating text)")->execute();

$schema = $session->getSchema("food");

$schema->createCollection("trees");
$schema->dropCollection("trees");
$schema->createCollection("buildings");

print_r($schema->gettables());
print_r($schema->getcollections());

   
```

    Array
    (
        [fruit] => mysql_xdevapi\Table Object
            (
                [name] => fruit
            )
    )
    Array
    (
        [buildings] => mysql_xdevapi\Collection Object
            (
                [name] => buildings
            )
    )

       

</div>
