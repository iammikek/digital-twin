<!-- Source: PHP Documentation, php/doc-en, reference/bc/functions/bcsub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bcsub

Subtract one arbitrary precision number from another

# Description

    string bcsub(string $num1, string $num2, [int $scale = null])

Subtracts `num2` from `num1`.

# 

# Return Values

The result of the subtraction, as a string.

# Changelog

| Version | Description              |
|---------|--------------------------|
| 8.0.0   | `scale` is now nullable. |

# Examples

<div class="example">

<div class="title">

`bcsub` example

</div>

```
<?php

$a = '1.234';
$b = '5';

echo bcsub($a, $b);     // -3
echo bcsub($a, $b, 4);  // -3.7660

?>

   
```

</div>

# See Also

`bcadd`, BcMath\Number::sub
