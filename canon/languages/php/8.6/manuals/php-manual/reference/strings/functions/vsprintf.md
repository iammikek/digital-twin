<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/vsprintf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

vsprintf

Return a formatted string

# Description

    string vsprintf(string $format, array $values)

Operates as `sprintf` but accepts an array of arguments, rather than a variable number of arguments.

# Parameters

`values`  

# Return Values

Return array values as a formatted string according to `format`.

# Errors/Exceptions

# Changelog

# Examples

<div class="example">

<div class="title">

`vsprintf`: zero-padded integers

</div>

```
<?php
print vsprintf("%04d-%02d-%02d", explode('-', '1988-8-1'));
?>

    
```

    1988-08-01

        

</div>

# See Also

`printf`, `sprintf`, `fprintf`, `vprintf`, `vfprintf`, `sscanf`, `fscanf`, `number_format`, `date`
