<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/schema/getcollection.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Schema::getCollection

Get collection from schema

# Description

    mysql_xdevapi\Collection mysql_xdevapi\Schema::getCollection(string $name)

Get a collection from the schema.

# Parameters

`name`  
Collection name to retrieve.

# Return Values

The Collection object for the selected collection.

# Examples

<div class="example">

<div class="title">

mysql_xdevapi\Schema::getCollection example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS food")->execute();
$session->sql("CREATE DATABASE food")->execute();

$schema = $session->getSchema("food");
$schema->createCollection("trees");

// ...

$trees = $schema->getCollection("trees");

var_dump($trees);

   
```

    object(mysql_xdevapi\Collection)#3 (1) {
      ["name"]=>
      string(5) "trees"
    }

       

</div>
