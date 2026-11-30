<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionmethod/getmodifiers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionMethod::getModifiers

Gets the method modifiers

# Description

    int ReflectionMethod::getModifiers()

Returns a bitfield of the access modifiers for this method.

# Parameters

# Return Values

A numeric representation of the modifiers. The actual meaning of these modifiers are described under [predefined constants](#reflectionmethod.constants.modifiers).

# Examples

<div class="example">

<div class="title">

ReflectionMethod::getModifiers example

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
?>

    
```

    Modifiers for method foo():
    49
    final public static
    Modifiers for method bar():
    1
    public

        

</div>

# See Also

Reflection::getModifierNames
