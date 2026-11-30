<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/getserverversion.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::getServerVersion

Get server version

# Description

    int mysql_xdevapi\Session::getServerVersion()

Retrieve the MySQL server version for the session.

# Parameters

# Return Values

The MySQL server version for the session, as an integer such as "80012".

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::getServerVersion` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$version = $session->getServerVersion();

var_dump($version);

   
```

    int(80012)

       

</div>
