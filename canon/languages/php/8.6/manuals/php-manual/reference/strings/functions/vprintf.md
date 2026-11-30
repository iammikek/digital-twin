<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/vprintf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

vprintf

Output a formatted string

# Description

    int vprintf(string $format, array $values)

Display array values as a formatted string according to `format` (which is described in the documentation for `sprintf`).

Operates as `printf` but accepts an array of arguments, rather than a variable number of arguments.

# Parameters

`values`  

# Return Values

Returns the length of the outputted string.

# Errors/Exceptions

# Changelog

# Examples

<div class="example">

<div class="title">

`vprintf`: zero-padded integers

</div>

```
<?php
vprintf("%04d-%02d-%02d", explode('-', '1988-8-1'));
?>

    
```

    1988-08-01

        

</div>

# See Also

`printf`, `sprintf`, `fprintf`, `vsprintf`, `vfprintf`, `sscanf`, `fscanf`, `number_format`, `date`
