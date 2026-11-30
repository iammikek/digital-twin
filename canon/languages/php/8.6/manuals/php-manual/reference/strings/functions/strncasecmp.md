<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strncasecmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strncasecmp

Binary safe case-insensitive string comparison of the first n characters

# Description

    int strncasecmp(string $string1, string $string2, int $length)

This function is similar to `strcasecmp`, with the difference that you can specify the (upper limit of the) number of characters from each string to be used in the comparison.

# Parameters

`string1`  
The first string.

`string2`  
The second string.

`length`  
The length of strings to be used in the comparison.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`strncasecmp` example

</div>

```
<?php

$var1 = 'Hello John';
$var2 = 'hello Doe';
if (strncasecmp($var1, $var2, 5) === 0) {
    echo 'First 5 characters of $var1 and $var2 are equal in a case-insensitive string comparison';
}
?>

    
```

</div>

# See Also

`strncmp`, `preg_match`, `substr_compare`, `strcasecmp`, `stristr`, `substr`
