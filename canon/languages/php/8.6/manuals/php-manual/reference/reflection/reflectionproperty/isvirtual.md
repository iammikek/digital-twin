<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/isvirtual.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::isVirtual

Determines if a property is virtual

# Description

    bool ReflectionProperty::isVirtual()

Determines if a property is virtual.

# Parameters

# Return Values

Returns `true` if the property is virtual, `false` otherwise.

# Examples

<div id="reflectionproperty.isvirtual.example.basic" class="example">

<div class="title">

ReflectionProperty::isVirtual example

</div>

```
<?php
class Example
{
    // None of the hooks reference the property,
    // so this is virtual.
    public string $name { get => "Name here"; }

    // This hook references the property by name,
    // so it is not virtual.
    public int $age {
        set {
            if ($value <= 0) {
               throw new \InvalidArgumentException();
            }
            $this->age = $value;
        }
    }

    // Non-hooked properties are always not-virtual.
    public string $job;
}

$rClass = new \ReflectionClass(Example::class);

var_dump($rClass->getProperty('name')->isVirtual());
var_dump($rClass->getProperty('age')->isVirtual());
var_dump($rClass->getProperty('job')->isVirtual());
?>

   
```

    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

Virtual properties
