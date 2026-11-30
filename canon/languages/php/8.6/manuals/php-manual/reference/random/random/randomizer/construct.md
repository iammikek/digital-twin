<!-- Source: PHP Documentation, php/doc-en, reference/random/random/randomizer/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Random\Randomizer::\_\_construct

Constructs a new Randomizer

# Description

<div data-wrapper="1" role="Random\\Randomizer">

public

</div>

<div data-wrapper="1" role="Random\\Randomizer">

Random\Randomizer::\_\_construct

</div>

<div data-wrapper="1" role="Random\\Randomizer">

Random\Engine

</div>

<div data-wrapper="1" role="Random\\Randomizer">

null

</div>

<div data-wrapper="1" role="Random\\Randomizer">

engine

</div>

<div data-wrapper="1" role="Random\\Randomizer">

null

</div>

# Parameters

`engine`  
The `Random\Engine` to use to generate randomness.

If `engine` is omitted or `null`, a new `Random\Engine\Secure` object will be used.

# Examples

<div class="example">

<div class="title">

`Random\Randomizer::__construct` example

</div>

```
<?php
$r = new \Random\Randomizer();
$r = new \Random\Randomizer(new \Random\Engine\Mt19937());
?>

   
```

</div>
