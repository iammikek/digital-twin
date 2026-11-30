<!-- Source: PHP Documentation, php/doc-en, reference/random/random/engine/mt19937/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Random\Engine\Mt19937::\_\_construct

Constructs a new Mt19937 engine

# Description

<div data-wrapper="1" role="Random\\Engine\\Mt19937">

public

</div>

<div data-wrapper="1" role="Random\\Engine\\Mt19937">

Random\Engine\Mt19937::\_\_construct

</div>

<div data-wrapper="1" role="Random\\Engine\\Mt19937">

int

</div>

<div data-wrapper="1" role="Random\\Engine\\Mt19937">

null

</div>

<div data-wrapper="1" role="Random\\Engine\\Mt19937">

seed

</div>

<div data-wrapper="1" role="Random\\Engine\\Mt19937">

null

</div>

<div data-wrapper="1" role="Random\\Engine\\Mt19937">

int

</div>

<div data-wrapper="1" role="Random\\Engine\\Mt19937">

mode

</div>

<div data-wrapper="1" role="Random\\Engine\\Mt19937">

MT_RAND_MT19937

</div>

# Parameters

`seed`  
Fills the state with values generated with a linear congruential generator that was seeded with `seed` interpreted as an unsigned 32 bit integer.

If `seed` is omitted or `null`, a random unsigned 32 bit integer will be used.

`mode`  
Use one of the following constants to specify the implementation of the algorithm to use. `MT_RAND_MT19937`: The correct Mt19937 implementation., `MT_RAND_PHP`: An incorrect implementation for backwards compatibility with `mt_srand` prior to PHP 7.1.0.

# Examples

<div class="example">

<div class="title">

`Random\Engine\Mt19937::__construct` example

</div>

```
<?php
// Uses a random 32 Bit seed.
$e = new \Random\Engine\Mt19937();

$r = new \Random\Randomizer($e);
?>

   
```

</div>
