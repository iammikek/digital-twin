<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/schemaobject/getschema.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SchemaObject::getSchema

Get schema object

# Description

    mysql_xdevapi\Schema mysql_xdevapi\SchemaObject::getSchema()

Used by other objects to retrieve a schema object.

# Parameters

# Return Values

The current Schema object.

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
