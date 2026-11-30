<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionenum/getcase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionEnum::getCase

Returns a specific case of an Enum

# Description

    ReflectionEnumUnitCase ReflectionEnum::getCase(string $name)

Returns the reflection object for a specific Enum case by name. If the requested case is not defined, a `ReflectionException` is thrown.

# Parameters

`name`  
The name of the case to retrieve.

# Return Values

An instance of `ReflectionEnumUnitCase` or `ReflectionEnumBackedCase`, as appropriate.

# Examples

<div class="example">

<div class="title">

ReflectionEnum::getCase example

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

$rCase = $rEnum->getCase('Clubs');

var_dump($rCase->getValue());
?>

    
```

    enum(Suit::Clubs)

        

</div>

# See Also

[Enumerations](#language.enumerations), ReflectionEnum::getCases, ReflectionEnum::hasCase, ReflectionEnum::isBacked
