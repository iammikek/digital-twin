<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionenum/getbackingtype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionEnum::getBackingType

Gets the backing type of an Enum, if any

# Description

    ReflectionNamedType ReflectionEnum::getBackingType()

If the enumeration is a Backed Enum, this method will return an instance of `ReflectionType` for the backing type of the Enum. If it is not a Backed Enum, it will return `null`.

# Parameters

# Return Values

An instance of `ReflectionNamedType`, or `null` if the Enum has no backing type.

# Changelog

| Version | Description |
|----|----|
| 8.2.0 | The return type is now declared as `?ReflectionNamedType`. Previously, `?ReflectionType` was declared. |

# Examples

<div class="example">

<div class="title">

ReflectionEnum::getBackingType example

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

$rBackingType = $rEnum->getBackingType();

var_dump((string) $rBackingType);
?>

    
```

    string(6) "string"

        

</div>

# See Also

[Enumerations](#language.enumerations), ReflectionEnum::isBacked
