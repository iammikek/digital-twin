<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionenum/hascase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionEnum::hasCase

Checks for a case on an Enum

# Description

    bool ReflectionEnum::hasCase(string $name)

Determines if a given case is defined on an Enum.

# Parameters

`name`  
The case to check for.

# Return Values

`true` if the case is defined, `false` if not.

# Examples

<div class="example">

<div class="title">

ReflectionEnum::hasCase example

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

var_dump($rEnum->hasCase('Hearts'));
var_dump($rEnum->hasCase('Horseshoes'));
?>

    
```

    bool(true)
    bool(false)

        

</div>

# See Also

[Enumerations](#language.enumerations), ReflectionEnum::getCase, ReflectionEnum::getCases
