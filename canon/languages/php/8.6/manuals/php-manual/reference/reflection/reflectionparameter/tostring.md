<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionparameter/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionParameter::\_\_toString

To string

# Description

    string ReflectionParameter::__toString()

Get a human-readable description of the parameter.

# Parameters

# Return Values

The string.

# Examples

<div class="example">

<div class="title">

ReflectionParameter::\_\_toString example

</div>

```
<?php
echo new ReflectionParameter('substr', 0);
?>

    
```

    Parameter #0 [ <required> string $string ]

        

</div>

# See Also

ReflectionFunction::\_\_toString, ReflectionMethod::\_\_toString, [\_\_toString()](#object.tostring)
