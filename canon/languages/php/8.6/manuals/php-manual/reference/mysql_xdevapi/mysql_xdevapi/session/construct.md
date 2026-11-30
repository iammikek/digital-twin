<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::\_\_construct

Description constructor

# Description

private

mysql_xdevapi\Session::\_\_construct

A Session object, as initiated by getSession().

# Parameters

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::__construct` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");
$session->close();
?>

   
```

</div>
