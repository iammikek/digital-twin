<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/table/existsindatabase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Table::existsInDatabase

Check if table exists in database

# Description

    bool mysql_xdevapi\Table::existsInDatabase()

Verifies if this table exists in the database.

# Parameters

# Return Values

Returns `true` if table exists in the database, else `false` if it does not.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Table::existsInDatabase` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("DROP DATABASE IF EXISTS addressbook")->execute();
$session->sql("CREATE DATABASE addressbook")->execute();
$session->sql("CREATE TABLE addressbook.names(name text, age int)")->execute();
$session->sql("INSERT INTO addressbook.names values ('John', 42), ('Sam', 33)")->execute();

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

if ($table->existsInDatabase()) {
  echo "Yes, this table still exists in the session's schema.";
}
?>

   
```

    Yes, this table still exists in the session's schema.

       

</div>
