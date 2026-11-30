<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/databaseobject/getsession.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DatabaseObject::getSession

Get session name

# Description

    mysql_xdevapi\Session mysql_xdevapi\DatabaseObject::getSession()

Fetch session associated to the database object.

# Parameters

# Return Values

The Session object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\DatabaseObject::getSession` example

</div>

```
<?php

$session = $dbObj->getSession();

?>

   
```

</div>
