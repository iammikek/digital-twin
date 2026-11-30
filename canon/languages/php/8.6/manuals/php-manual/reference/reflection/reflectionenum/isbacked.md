<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionenum/isbacked.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionEnum::isBacked

Determines if an Enum is a Backed Enum

# Description

    bool ReflectionEnum::isBacked()

A Backed Enum is one that has a native backing scalar equivalent, either a `string` or an `int`. Not all Enums are backed.

# Parameters

# Return Values

`true` if the Enum has a backing scalar, `false` if not.

# Examples

<div class="example">

<div class="title">

ReflectionEnum::isBacked example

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

enum BackedSuit: string
{
    case Hearts = 'H';
    case Diamonds = 'D';
    case Clubs = 'C';
    case Spades = 'S';
}

var_dump((new ReflectionEnum(Suit::class))->isBacked());
var_dump((new ReflectionEnum(BackedSuit::class))->isBacked());
?>

    
```

    bool(false)
    bool(true)

        

</div>

# See Also

[Enumerations](#language.enumerations), ReflectionEnum::getBackingType
