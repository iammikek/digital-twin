<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-scan0.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_scan0

Scan for 0

# Description

    int gmp_scan0(GMP $num1, int $start)

Scans `num1`, starting with bit `start`, towards more significant bits, until the first clear bit is found.

# Parameters

`num1`  
The number to scan.

`start`  
The starting bit.

# Return Values

Returns the index of the found bit, as an `int`. The index starts from 0.

If no clear bit is found, `-1` is returned.

# Errors/Exceptions

Throws a ValueError if `start` is negative or, as of PHP 8.5.0, too large.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_scan0` example

</div>

```
<?php
// "0" bit is found at position 3. index starts at 0
$s1 = gmp_init("10111", 2);
echo gmp_scan0($s1, 0) . "\n";

// "0" bit is found at position 7. index starts at 5
$s2 = gmp_init("101110000", 2);
echo gmp_scan0($s2, 5) . "\n";
?>

    
```

    3
    7

        

</div>
