<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strncmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strncmp

Binary safe string comparison of the first n characters

# Description

    int strncmp(string $string1, string $string2, int $length)

This function is similar to `strcmp`, with the difference that you can specify the (upper limit of the) number of characters from each string to be used in the comparison.

Note that this comparison is case sensitive.

# Parameters

`string1`  
The first string.

`string2`  
The second string.

`length`  
Number of characters to use in the comparison.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`strncmp` example

</div>

```
<?php

$var1 = 'Hello John';
$var2 = 'Hello Doe';
if (strncmp($var1, $var2, 5) === 0) {
    echo 'First 5 characters of $var1 and $var2 are equal in a case-sensitive string comparison';
}
?>

    
```

</div>

# See Also

`strncasecmp`, `preg_match`, `substr_compare`, `strcmp`, `strstr`, `substr`
