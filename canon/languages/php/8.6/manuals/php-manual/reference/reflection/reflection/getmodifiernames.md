<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflection/getmodifiernames.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Reflection::getModifierNames

Gets modifier names

# Description

    array Reflection::getModifierNames(int $modifiers)

Gets modifier names.

# Parameters

`modifiers`  
Bitfield of the modifiers to get.

# Return Values

An array of modifier names.

# Examples

<div class="example">

<div class="title">

Reflection::getModifierNames example

</div>

```
<?php
class Testing
{
    final public static function foo()
    {
        return;
    }

    public function bar()
    {
        return;
    }
}

$foo = new ReflectionMethod('Testing', 'foo');

echo "Modifiers for method foo():\n";
echo $foo->getModifiers() . "\n";
echo implode(' ', Reflection::getModifierNames($foo->getModifiers())) . "\n";

$bar = new ReflectionMethod('Testing', 'bar');

echo "Modifiers for method bar():\n";
echo $bar->getModifiers() . "\n";
echo implode(' ', Reflection::getModifierNames($bar->getModifiers()));

    
```

    Modifiers for method foo():
    261
    final public static
    Modifiers for method bar():
    65792
    public

        

</div>

# See Also

ReflectionClass::getModifiers, ReflectionClassConstant::getModifiers, ReflectionMethod::getModifiers, ReflectionProperty::getModifiers
