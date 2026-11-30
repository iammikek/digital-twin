<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/getschema.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::getSchema

Get a new schema object

# Description

    mysql_xdevapi\Schema mysql_xdevapi\Session::getSchema(string $schema_name)

A new Schema object for the provided schema name.

# Parameters

`schema_name`  
Name of the schema (database) to fetch a Schema object for.

# Return Values

A Schema object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::getSchema` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$schema  = $session->getSchema("addressbook");

print_r($schema);

   
```

    mysql_xdevapi\Schema Object
    (
        [name] => addressbook
    )

       

</div>
