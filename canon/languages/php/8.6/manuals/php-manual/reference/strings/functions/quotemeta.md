<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/quotemeta.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

quotemeta

Quote meta characters

# Description

    string quotemeta(string $string)

Returns a version of str with a backslash character (`\`) before every character that is among these:

    . \ + * ? [ ^ ] ( $ )

# Parameters

`string`  
The input string.

# Return Values

Returns the string with meta characters quoted. If an empty string is given as `string`, an empty string is returned.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Returns an empty string, instead of `false`, when `string` is empty. |

# Examples

<div class="example">

<div class="title">

`quotemeta` example

</div>

```
<?php

var_dump(quotemeta('PHP is a popular scripting language. Fast, flexible, and pragmatic.'));
?>

    
```

    string(69) "PHP is a popular scripting language\. Fast, flexible, and pragmatic\."

        

</div>

# Notes

# See Also

`addslashes`, `addcslashes`, `htmlentities`, `htmlspecialchars`, `nl2br`, `stripslashes`, `stripcslashes`, `preg_quote`
