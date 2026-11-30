<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-strval.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_strval

Convert GMP number to string

# Description

    string gmp_strval(GMP $num, [int $base = 10])

Convert GMP number to string representation in base `base`. The default base is 10.

# Parameters

`num`  
The GMP number that will be converted to a string.

`base`  
The base of the returned number. The default base is 10. Allowed values for the base are from 2 to 62 and -2 to -36.

# Return Values

The number, as a `string`.

# Errors/Exceptions

Throws a ValueError if `base` is not between `2` and `62`, or `-2` and `-36`.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

Converting a GMP number to a string

</div>

```
<?php
$a = gmp_init("0x41682179fbf5");
printf("Decimal: %s, 36-based: %s", gmp_strval($a), gmp_strval($a,36));
?>

    
```

</div>
