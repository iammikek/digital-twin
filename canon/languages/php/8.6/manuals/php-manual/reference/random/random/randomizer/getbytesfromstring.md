<!-- Source: PHP Documentation, php/doc-en, reference/random/random/randomizer/getbytesfromstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Random\Randomizer::getBytesFromString

Get random bytes from a source string

# Description

    string Random\Randomizer::getBytesFromString(string $string, int $length)

Generates a string containing uniformly selected random bytes from the input `string` with the requested `length`.

The chance for a byte to be selected is proportional to its share of the input `string`. If each byte occurs the same amount of times, each byte is equally likely to be selected.

# Parameters

`string`  
The `string` from which the returned bytes are selected.

`length`  
The length of the random `string` that should be returned in bytes; must be `1` or greater.

# Return Values

A `string` containing the requested number of random bytes taken from the input `string`.

# Errors/Exceptions

- If `string` is empty, a `ValueError` will be thrown.

- If the value of `length` is less than `1`, a `ValueError` will be thrown.

# Examples

<div class="example">

<div class="title">

Random\Randomizer::getBytesFromString example

</div>

```
<?php
$randomizer = new \Random\Randomizer();

printf(
    "%s.example.com",
    $randomizer->getBytesFromString('abcdefghijklmnopqrstuvwxyz0123456789', 16)
);
?>

   
```

    3zsw04eiubcf82jd.example.com

       

</div>

<div class="example">

<div class="title">

Generate a random code for multi-factor authentication

</div>

```
<?php
// The Secure engine is the default, but we make it explicit, because
// multi-factor codes are security sensitive.
$randomizer = new \Random\Randomizer(new \Random\Engine\Secure());

echo implode('-', str_split($randomizer->getBytesFromString('0123456789', 20), 5));
?>

   
```

    11551-80418-27047-42075

       

</div>

<div class="example">

<div class="title">

Select from a string with a non-uniform distribution

</div>

```
<?php
$randomizer = new \Random\Randomizer();

echo $randomizer->getBytesFromString('aaaaabcdef', 20);
?>

   
```

    fddacbeaaeaaacaaaaca

       

</div>

# See Also

Random\Randomizer::getBytes
