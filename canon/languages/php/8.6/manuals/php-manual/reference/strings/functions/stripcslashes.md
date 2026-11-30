<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/stripcslashes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

stripcslashes

Un-quote string quoted with

addcslashes

# Description

    string stripcslashes(string $string)

Returns a string with backslashes stripped off. Recognizes C-like `\n`, `\r` ..., octal and hexadecimal representation.

# Parameters

`string`  
The string to be unescaped.

# Return Values

Returns the unescaped string.

# Examples

<div class="example">

<div class="title">

`stripcslashes` example

</div>

```
<?php

var_dump(stripcslashes('I\'d have a coffee.\nNot a problem.') === "I'd have a coffee.
Not a problem."); // true
?>

    
```

</div>

# See Also

`addcslashes`
