<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/schema/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Schema::\_\_construct

Schema constructor

# Description

private

mysql_xdevapi\Schema::\_\_construct

The Schema object provides full access to the schema (database).

# Parameters

# Examples

<div class="example">

<div class="title">

mysql_xdevapi\Schema::\_\_construct example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS food")->execute();
$session->sql("CREATE DATABASE food")->execute();
$session->sql("CREATE TABLE food.fruit(name text, rating text)")->execute();

$schema = $session->getSchema("food");
$schema->createCollection("trees");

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
        [trees] => mysql_xdevapi\Collection Object
            (
                [name] => trees
            )
    )

       

</div>
