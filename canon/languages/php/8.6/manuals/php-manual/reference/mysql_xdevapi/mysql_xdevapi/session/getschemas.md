<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/getschemas.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::getSchemas

Get the schemas

# Description

    array mysql_xdevapi\Session::getSchemas()

Get schema objects for all schemas available to the session.

# Parameters

# Return Values

An array containing objects that represent all of the schemas available to the session.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::getSchemas` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$schemas  = $session->getSchemas();

print_r($schemas);

   
```

    Array
    (
        [0] => mysql_xdevapi\Schema Object
            (
                [name] => addressbook
            )
        [1] => mysql_xdevapi\Schema Object
            (
                [name] => information_schema
            )
        ...

       

</div>
