<!-- Source: PHP Documentation, php/doc-en, language/predefined/backedenum/tryfrom.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

BackedEnum::tryFrom

Maps a scalar to an enum instance or null

# Description

    static BackedEnum::tryFrom(int $value)

The tryFrom method translates a `string` or `int` into the corresponding Enum case, if any. If there is no matching case defined, it will return null.

# Parameters

`value`  
The scalar value to map to an enum case.

# Return Values

A case instance of this enumeration, or `null` if not found.

# Examples

<div class="example">

<div class="title">

Basic usage

</div>

The following example illustrates how enum cases are returned.

```
<?php
enum Suit: string
{
    case Hearts = 'H';
    case Diamonds = 'D';
    case Clubs = 'C';
    case Spades = 'S';
}

$h = Suit::tryFrom('H');

var_dump($h);

$b = Suit::tryFrom('B') ?? Suit::Spades;

var_dump($b);
?>

   
```

    enum(Suit::Hearts)
    enum(Suit::Spades)

       

</div>

# See Also

UnitEnum::cases, BackedEnum::from
