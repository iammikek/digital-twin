<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclass/getendline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClass::getEndLine

Gets end line

# Description

    int ReflectionClass::getEndLine()

Gets end line number from a user-defined class definition.

# Parameters

# Return Values

The ending line number of the user defined class, or `false` if unknown.

# Examples

<div class="example">

<div class="title">

ReflectionClass::getEndLine example

</div>

```
<?php
// Test Class
class TestClass { }

$rc = new ReflectionClass('TestClass');

echo $rc->getEndLine();
?>

    
```

    3

        

</div>

# See Also

ReflectionClass::getStartLine
