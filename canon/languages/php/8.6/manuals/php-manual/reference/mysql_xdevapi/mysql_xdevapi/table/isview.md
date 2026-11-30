<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/table/isview.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Table::isView

Check if table is view

# Description

    bool mysql_xdevapi\Table::isView()

Determine if the underlying object is a view or not.

# Parameters

# Return Values

`true` if the underlying object is a view, otherwise `false`.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Table::isView` example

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

if ($table->isView()) {
    echo "This is a view.";
} else {
    echo "This is not a view.";
}
?>

   
```

    This is not a view.

       

</div>
