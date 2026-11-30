<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strpbrk.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strpbrk

Search a string for any of a set of characters

# Description

    string strpbrk(string $string, string $characters)

`strpbrk` searches the `string` string for any of the characters in `characters`.

# Parameters

`string`  
The string where `characters` is looked for.

`characters`  
This parameter is case sensitive.

# Return Values

Returns a string starting from the character found, or `false` if it is not found.

# Errors/Exceptions

Throws a ValueError if `characters` is empty.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `characters` is empty. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`strpbrk` example

</div>

```
<?php

$text = 'This is a Simple text.';

// this echoes "is is a Simple text." because 'i' is matched first
echo strpbrk($text, 'mi'), PHP_EOL;

// this echoes "Simple text." because chars are case sensitive
echo strpbrk($text, 'S'), PHP_EOL;
?>

    
```

</div>

# See Also

`strpos`, `strstr`, `preg_match`
