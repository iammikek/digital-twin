<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionfunctionabstract/isdeprecated.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionFunctionAbstract::isDeprecated

Checks if deprecated

# Description

    bool ReflectionFunctionAbstract::isDeprecated()

Checks whether the function is deprecated.

# Parameters

# Return Values

`true` if it's deprecated, otherwise `false`

# Examples

<div class="example">

<div class="title">

ReflectionFunctionAbstract::isDeprecated example

</div>

```
<?php
$rf = new ReflectionFunction('ereg');
var_dump($rf->isDeprecated());
?>

    
```

    bool(true)

        

</div>

# See Also

`Deprecated`, ReflectionFunctionAbstract::getDocComment
