<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionenumbackedcase/getbackingvalue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionEnumBackedCase::getBackingValue

Gets the scalar value backing this Enum case

# Description

    int ReflectionEnumBackedCase::getBackingValue()

Gets the scalar value backing this Enum case.

# Parameters

# Return Values

The scalar equivalent of this enum case.

# Examples

<div class="example">

<div class="title">

ReflectionEnum::getBackingValue example

</div>

```
<?php
enum Suit: string
{
    case Hearts = 'H';
    case Diamonds = 'D';
    case Clubs = 'C';
    case Spades = 'S';
}

$rEnum = new ReflectionEnum(Suit::class);

$rCase = $rEnum->getCase('Spades');

var_dump($rCase->getBackingValue());
?>

    
```

    string(1) "S"

        

</div>

# See Also

[Enumerations](#language.enumerations)
