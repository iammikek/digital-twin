<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionenumunitcase/getvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionEnumUnitCase::getValue

Gets the enum case object described by this reflection object

# Description

    UnitEnum ReflectionEnumUnitCase::getValue()

Returns the enum case object described by this reflection object.

# Parameters

# Return Values

The enum case object described by this reflection object.

# Examples

<div class="example">

<div class="title">

ReflectionEnum::getValue example

</div>

```
<?php
enum Suit
{
    case Hearts;
    case Diamonds;
    case Clubs;
    case Spades;
}

$rEnum = new ReflectionEnum(Suit::class);

$rCase = $rEnum->getCase('Diamonds');

var_dump($rCase->getValue());
?>

    
```

    enum(Suit::Diamonds)

        

</div>

# See Also

[Enumerations](#language.enumerations)
