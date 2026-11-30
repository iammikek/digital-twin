<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::close

Close session

# Description

    bool mysql_xdevapi\Session::close()

Close the session with the server.

# Parameters

# Return Values

`true` if the session closed.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::close` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$schema = $session->getSchema("addressbook");
$table  = $schema->getTable("names");

$session->close();

   
```

</div>
