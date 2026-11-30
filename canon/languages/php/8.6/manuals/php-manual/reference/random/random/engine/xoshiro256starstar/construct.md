<!-- Source: PHP Documentation, php/doc-en, reference/random/random/engine/xoshiro256starstar/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Random\Engine\Xoshiro256StarStar::\_\_construct

Constructs a new xoshiro256\*\* engine

# Description

<div data-wrapper="1" role="Random\\Engine\\Xoshiro256StarStar">

public

</div>

<div data-wrapper="1" role="Random\\Engine\\Xoshiro256StarStar">

Random\Engine\Xoshiro256StarStar::\_\_construct

</div>

<div data-wrapper="1" role="Random\\Engine\\Xoshiro256StarStar">

string

</div>

<div data-wrapper="1" role="Random\\Engine\\Xoshiro256StarStar">

int

</div>

<div data-wrapper="1" role="Random\\Engine\\Xoshiro256StarStar">

null

</div>

<div data-wrapper="1" role="Random\\Engine\\Xoshiro256StarStar">

seed

</div>

<div data-wrapper="1" role="Random\\Engine\\Xoshiro256StarStar">

null

</div>

# Parameters

`seed`  
How the internal 256 bit (32 byte) state consisting of four unsigned 64 bit integers is seeded depends on the type used as the `seed`.

| Type | Description |
|----|----|
| `null` | Fills the state with 32 random bytes generated using the CSPRNG. |
| `int` | Fills the state with four consecutive values generated with the SplitMix64 algorithm that was seeded with `seed` interpreted as an unsigned 64 bit integer. |
| `string` | Fills the state by interpreting a 32 byte `string` as four little-endian unsigned 64 bit integers. |

# Errors/Exceptions

- If the length of a `string` `seed` is not 32 bytes, a `ValueError` will be thrown.

- If a `string` `seed` consists of 32 NUL bytes (`"\x00"`), a `ValueError` will be thrown.

# Examples

<div class="example">

<div class="title">

`Random\Engine\Xoshiro256StarStar::__construct` example

</div>

```
<?php
// Uses a random 256 Bit seed.
$e = new \Random\Engine\Xoshiro256StarStar();

$r = new \Random\Randomizer($e);
?>

   
```

</div>

<div class="example">

<div class="title">

Deriving a seed from a `string`

</div>

```
<?php
$string = "My string seed";

// Hash the string with SHA-256 using binary output to turn the
// $string into a 256 Bit seed. Using the same string will result
// in the same sequence of randomness.
$e = new \Random\Engine\Xoshiro256StarStar(
    hash('sha256', $string, binary: true)
);

echo bin2hex($e->generate()), "\n";
?>

   
```

    6e013453678388c2

       

</div>
