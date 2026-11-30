<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/strnatcasecmp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

strnatcasecmp

Case insensitive string comparisons using a "natural order" algorithm

# Description

    int strnatcasecmp(string $string1, string $string2)

This function implements a comparison algorithm that orders alphanumeric strings in the way a human being would. The behaviour of this function is similar to `strnatcmp`, except that the comparison is not case sensitive. For more information see: Martin Pool's [Natural Order String Comparison](https://github.com/sourcefrog/natsort) page.

# Parameters

`string1`  
The first string.

`string2`  
The second string.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`strnatcasecmp` example

</div>

```
<?php

var_dump(strnatcasecmp('Apple', 'Banana'));
var_dump(strnatcasecmp('Banana', 'Apple'));
var_dump(strnatcasecmp('apple', 'Apple'));
?>

    
```

    int(-1)
    int(1)
    int(0)

        

</div>

# See Also

`preg_match`, `strcmp`, `strcasecmp`, `substr`, `stristr`, `strncasecmp`, `strncmp`, `strstr`, `setlocale`
