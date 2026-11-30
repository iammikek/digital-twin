<!-- Source: PHP Documentation, php/doc-en, reference/uopz/functions/uopz-undefine.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

uopz_undefine

Undefine a constant

# Description

    bool uopz_undefine(string $constant)

    bool uopz_undefine(string $class, string $constant)

Removes the constant at runtime

# Parameters

`class`  
The name of the class containing `constant`

`constant`  
The name of an existing constant

# Return Values

# Examples

<div class="example">

<div class="title">

`uopz_undefine` example

</div>

```
<?php
define("MY", true);

uopz_undefine("MY");

var_dump(defined("MY"));
?>

   
```

    bool(false)

       

</div>
