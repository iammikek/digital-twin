<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::\_\_construct

Constructs a ReflectionExtension

# Description

<div data-wrapper="1" role="ReflectionExtension">

public

</div>

<div data-wrapper="1" role="ReflectionExtension">

ReflectionExtension::\_\_construct

</div>

<div data-wrapper="1" role="ReflectionExtension">

string

</div>

<div data-wrapper="1" role="ReflectionExtension">

name

</div>

Construct a `ReflectionExtension` `object`.

# Parameters

`name`  
Name of the extension.

# Errors/Exceptions

Throws `ReflectionException` if the extension to reflect does not exist.

# Examples

<div class="example">

<div class="title">

`ReflectionExtension` example

</div>

```
<?php
$ext = new ReflectionExtension('Reflection');

printf('Extension: %s (version: %s)', $ext->getName(), $ext->getVersion());
?>

    
```

    Extension: Reflection (version: 8.3.17)

        

</div>

# See Also

ReflectionExtension::info, [Constructors](#language.oop5.decon.constructor)
