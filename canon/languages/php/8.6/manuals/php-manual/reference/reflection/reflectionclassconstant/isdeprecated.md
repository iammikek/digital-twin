<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclassconstant/isdeprecated.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClassConstant::isDeprecated

Checks if deprecated

# Description

    bool ReflectionClassConstant::isDeprecated()

Checks whether the class constant is deprecated.

# Parameters

# Return Values

`true` if it's deprecated, otherwise `false`

# Examples

<div class="example">

<div class="title">

ReflectionClassConstant::isDeprecated example

</div>

```
<?php
class Basket {
    #[\Deprecated(message: 'use Basket::APPLE instead')]
    public const APLE = 'apple';

    public const APPLE = 'apple';
}
$classConstant = new ReflectionClassConstant('Basket', 'APLE');
var_dump($classConstant->isDeprecated());
?>

   
```

    bool(true)

       

</div>

# See Also

Deprecated

ReflectionClassConstant::getDocComment
