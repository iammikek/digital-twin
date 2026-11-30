<!-- Source: PHP Documentation, php/doc-en, language/predefined/unitenum/cases.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

UnitEnum::cases

Generates a list of cases on an enum

# Description

    array UnitEnum::cases()

This method will return a packed array of all cases in an enumeration, in order of declaration.

# Parameters

# Return Values

An array of all defined cases of this enumeration, in order of declaration.

# Examples

<div class="example">

<div class="title">

Basic usage

</div>

The following example illustrates how enum cases are returned.

```
<?php
enum Suit
{
    case Hearts;
    case Diamonds;
    case Clubs;
    case Spades;
}

var_dump(Suit::cases());

   
```

    array(4) {
      [0]=>
      enum(Suit::Hearts)
      [1]=>
      enum(Suit::Diamonds)
      [2]=>
      enum(Suit::Clubs)
      [3]=>
      enum(Suit::Spades)
    }

       

</div>
