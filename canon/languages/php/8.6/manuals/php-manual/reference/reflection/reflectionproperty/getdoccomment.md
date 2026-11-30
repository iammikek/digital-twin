<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionproperty/getdoccomment.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionProperty::getDocComment

Gets the property doc comment

# Description

    string ReflectionProperty::getDocComment()

Gets the doc comment for a property.

# Parameters

# Return Values

The doc comment if it exists, otherwise `false`.

# Examples

<div class="example">

<div class="title">

ReflectionProperty::getDocComment example

</div>

```
<?php
class Str
{
    /**
     * @var int  The length of the string
     */
    public $length = 5;
}

$prop = new ReflectionProperty('Str', 'length');

var_dump($prop->getDocComment());

?>

    
```

    string(53) "/**
         * @var int  The length of the string
         */"

        

</div>

<div class="example">

<div class="title">

Multiple property declarations

</div>

If multiple property declarations are preceded by a single doc comment, the doc comment refers to the first property only.

```
<?php
class Foo
{
    /** @var string */
    public $a, $b;
}
$class = new \ReflectionClass('Foo');
foreach ($class->getProperties() as $property) {
    echo $property->getName() . ': ' . var_export($property->getDocComment(), true) . PHP_EOL;
}
?>

    
```

    a: '/** @var string */'
    b: false

        

</div>

# See Also

ReflectionProperty::getModifiers, ReflectionProperty::getName, ReflectionProperty::getValue
