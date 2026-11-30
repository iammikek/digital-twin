<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/session/quotename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Session::quoteName

Add quotes

# Description

    string mysql_xdevapi\Session::quoteName(string $name)

A quoting function to escape SQL names and identifiers. It escapes the identifier given in accordance to the settings of the current connection. This escape function should not be used to escape values.

# Parameters

`name`  
The string to quote.

# Return Values

The quoted string.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\Session::quoteName` example

</div>

```
<?php
$session = mysql_xdevapi\getSession("mysqlx://user:password@localhost");

$first = "MySQL's test";
var_dump($first);
var_dump($session->quoteName($first));

$second = 'Another `test` "like" `this`';
var_dump($second);
var_dump($session->quoteName($second));
?>

   
```

    string(12) "MySQL's test"
    string(14) "`MySQL's test`"

    string(28) "Another `test` "like" `this`"
    string(34) "`Another ``test`` "like" ``this```"

       

</div>
