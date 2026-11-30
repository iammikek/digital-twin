<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionconstant/isdeprecated.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionConstant::isDeprecated

Checks if deprecated

# Description

    bool ReflectionConstant::isDeprecated()

Checks whether the constant is deprecated.

# Parameters

# Return Values

`true` if it's deprecated, otherwise `false`

# Examples

<div class="example">

<div class="title">

ReflectionConstant::isDeprecated example

</div>

```
<?php
// E_STRICT is deprecated as of PHP 8.4
var_dump((new ReflectionConstant('E_STRICT'))->isDeprecated());
?>

   
```

    bool(true)

       

</div>
