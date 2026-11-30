<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strcasecmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strcasecmp

Binary safe case-insensitive string comparison

# Description

    int strcasecmp(string $string1, string $string2)

Binary safe case-insensitive string comparison. The comparison is not locale aware; only ASCII letters are compared in a case-insensitive way.

# Parameters

`string1`  
The first string

`string2`  
The second string

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`strcasecmp` example

</div>

```
<?php
$var1 = "Hello";
$var2 = "hello";
if (strcasecmp($var1, $var2) == 0) {
    echo '$var1 is equal to $var2 in a case-insensitive string comparison';
}
?>

    
```

</div>

# See Also

`strcmp`, `preg_match`, `substr_compare`, `strncasecmp`, `stristr`, `substr`
