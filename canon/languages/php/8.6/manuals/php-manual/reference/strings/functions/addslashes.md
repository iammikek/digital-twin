<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/addslashes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

addslashes

Quote string with slashes

# Description

    string addslashes(string $string)

Returns a string with backslashes added before characters that need to be escaped. These characters are: single quote (`'`), double quote (`"`), backslash (`\`), NUL (the NUL byte)

A use case of `addslashes` is escaping the aforementioned characters in a string that is to be evaluated by PHP:

<div class="example">

<div class="title">

Escaping Characters

</div>

```
<?php
$str = "O'Reilly?";
eval("echo '" . addslashes($str) . "';");
?>

    
```

</div>

The `addslashes` is sometimes incorrectly used to try to prevent [SQL Injection](#security.database.sql-injection). Instead, database-specific escaping functions and/or prepared statements should be used.

# Parameters

`string`  
The string to be escaped.

# Return Values

Returns the escaped string.

# Examples

<div class="example">

<div class="title">

An `addslashes` example

</div>

```
<?php
$str = "Is your name O'Reilly?";

// Outputs: Is your name O\'Reilly?
echo addslashes($str);
?>

    
```

</div>

# See Also

`stripcslashes`, `stripslashes`, `addcslashes`, `htmlspecialchars`, `quotemeta`, `get_magic_quotes_gpc`
