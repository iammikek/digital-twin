<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/generateuuid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::generateUUID

Get new UUID

# Description

    string mysql_xdevapi\Session::generateUUID()

Generate a Universal Unique IDentifier (UUID) generated according to [RFC 4122](https://datatracker.ietf.org/doc/html/rfc4122).

# Parameters

# Return Values

The UUID; a string with a length of 32.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::generateUuid` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$uuid = $session->generateUuid();

var_dump($uuid);

   
```

    string(32) "484B18AC7980F8D4FE84613CDA5EE84B"

       

</div>
