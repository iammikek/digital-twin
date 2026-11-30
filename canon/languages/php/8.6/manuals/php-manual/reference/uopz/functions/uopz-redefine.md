<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-redefine.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_redefine

Redefine a constant

# Description

    bool uopz_redefine(string $constant, mixed $value)

    bool uopz_redefine(string $class, string $constant, mixed $value)

Redefines the given `constant` as `value`

# Parameters

`class`  
The name of the class containing the constant

`constant`  
The name of the constant

`value`  
The new value for the constant, must be a valid type for a constant variable

# Return Values

# Examples

<div class="example">

<div class="title">

`uopz_redefine` example

</div>

```
<?php
define("MY", 100);

uopz_redefine("MY", 1000);

echo MY;
?>

   
```

    1000

       

</div>
