<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/schema/existsindatabase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Schema::existsInDatabase

Check if exists in database

# Description

    bool mysql_xdevapi\Schema::existsInDatabase()

Checks if the current object (schema, table, collection, or view) exists in the schema object.

# Parameters

# Return Values

`true` if the schema, table, collection, or view still exists in the schema, else `false`.

# Examples

<div class="example">

<div class="title">

mysql_xdevapi\Schema::existsInDatabase example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS food")->execute();
$session->sql("CREATE DATABASE food")->execute();
$session->sql("CREATE TABLE food.fruit(name text, rating text)")->execute();

$schema = $session->getSchema("food");
$schema->createCollection("trees");

// ...

$trees = $schema->getCollection("trees");

// ...

// Is this collection still in the database (schema)?
if ($trees->existsInDatabase()) {
    echo "Yes, the 'trees' collection is still present.";
}

   
```

    Yes, the 'trees' collection is still present.

       

</div>
