<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/createschema.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::createSchema

Create new schema

# Description

    mysql_xdevapi\Schema mysql_xdevapi\Session::createSchema(string $schema_name)

Creates a new schema.

# Parameters

`schema_name`  
Name of the schema to create.

# Return Values

A Schema object on success, and emits an exception on failure.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::createSchema` example

</div>

```
<?php
$uri  = 'mysqlx://happyuser:password@127.0.0.1:33060/';
$sess = mysql_xdevapi\getSession($uri);

try {

    if ($schema = $sess->createSchema('fruit')) {
        echo "Info: I created a schema named 'fruit'\n";
    }
    
} catch (Exception $e) {

   echo $e->getMessage();

}
?>

   
```

    Info: I created a schema named 'fruit'

       

</div>
