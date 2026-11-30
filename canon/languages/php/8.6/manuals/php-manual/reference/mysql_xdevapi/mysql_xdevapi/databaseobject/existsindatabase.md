<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/databaseobject/existsindatabase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DatabaseObject::existsInDatabase

Check if object exists in database

# Description

    bool mysql_xdevapi\DatabaseObject::existsInDatabase()

Verifies if the database object refers to an object that exists in the database.

# Parameters

# Return Values

Returns `true` if object exists in the database, else `false` if it does not.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\DatabaseObject::existsInDatabase` example

</div>

```
<?php

$existInDb = $dbObj->existsInDatabase();

?>

   
```

</div>
