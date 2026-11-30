<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/sql.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::sql

Create SQL query

# Description

    mysql_xdevapi\SqlStatement mysql_xdevapi\Session::sql(string $query)

Create a native SQL statement. Placeholders are supported using the native "?" syntax. Use the `execute` method to execute the SQL statement.

# Parameters

`query`  
SQL statement to execute.

# Return Values

An SqlStatement object.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::sql` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$session->sql("CREATE DATABASE addressbook")->execute();
?>

   
```

</div>
