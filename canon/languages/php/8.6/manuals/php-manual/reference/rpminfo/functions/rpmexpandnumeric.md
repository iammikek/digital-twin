<!-- Source: PHP Documentation, php/doc-en, reference/rpminfo/functions/rpmexpandnumeric.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rpmexpandnumeric

Retrieve numerical value of a RPM macro

# Description

    int rpmexpandnumeric(string $text)

Retrieve numerical value of a RPM macro.

# Parameters

`text`  
Text with RPM macros to expand.

# Return Values

Macro expansion as a `int`. Boolean values (`Y` or `y` returns 1, `N` or `n` returns `0`) are permitted as well. An undefined macro returns `0`.

# Examples

<div class="example">

<div class="title">

A `rpmexpandnumeric` example

</div>

```
<?php
$bits = rpmexpandnumeric("%__isa_bits");
print_r($bits);
?>

   
```

    64

       

</div>

# See Also

rpmexpand
