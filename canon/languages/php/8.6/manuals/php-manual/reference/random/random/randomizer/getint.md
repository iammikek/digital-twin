<!-- Source: PHP Documentation, php/doc-en, reference/random/random/randomizer/getint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Random\Randomizer::getInt

Get a uniformly selected integer

# Description

    int Random\Randomizer::getInt(int $min, int $max)

# Parameters

`min`  
The lowest value to be returned.

`max`  
The highest value to be returned.

# Return Values

A uniformly selected integer from the closed interval \[`min`, `max`\]. Both `min` and `max` are possible return values.

# Errors/Exceptions

- If `max` is less than `min`, a `ValueError` will be thrown.

# Examples

<div class="example">

<div class="title">

`Random\Randomizer::getInt` example

</div>

```
<?php
$r = new \Random\Randomizer();

// Random integer in range:
echo $r->getInt(1, 100), "\n";
?>

   
```

    42

       

</div>

# See Also

random_int

Random\Randomizer::getFloat
