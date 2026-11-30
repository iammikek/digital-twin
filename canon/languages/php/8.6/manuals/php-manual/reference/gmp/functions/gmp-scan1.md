<!-- Source: PHP Documentation, php/doc-en, reference/gmp/functions/gmp-scan1.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gmp_scan1

Scan for 1

# Description

    int gmp_scan1(GMP $num1, int $start)

Scans `num1`, starting with bit `start`, towards more significant bits, until the first set bit is found.

# Parameters

`num1`  
The number to scan.

`start`  
The starting bit.

# Return Values

Returns the index of the found bit, as an `int`. If no set bit is found, -1 is returned.

# Errors/Exceptions

Throws a ValueError if `start` is negative or, as of PHP 8.5.0, too large.

Prior to PHP 8.0.0, an `E_WARNING` was raised instead.

# Examples

<div class="example">

<div class="title">

`gmp_scan1` example

</div>

```
<?php
// "1" bit is found at position 3. index starts at 0
$s1 = gmp_init("01000", 2);
echo gmp_scan1($s1, 0) . "\n";

// "1" bit is found at position 9. index starts at 5
$s2 = gmp_init("01000001111", 2);
echo gmp_scan1($s2, 5) . "\n";
?>

    
```

    3
    9

        

</div>
