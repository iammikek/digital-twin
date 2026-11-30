<!-- Source: PHP Documentation, php/doc-en, reference/random/random/randomizer/nextfloat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Random\Randomizer::nextFloat

Get a float from the right-open interval \[0.0, 1.0)

# Description

    float Random\Randomizer::nextFloat()

Returns a uniformly selected, equidistributed float from the right-open interval from `0.0` until, but not including, `1.0`.

The chance for returned float to be within a given right-open sub-interval is proportional to the size of the sub-interval. This means that the chance for a float to be *less than* `0.5` is 50 %, which is equal to the chance for a float to be *at least* `0.5`. Likewise the chance for a float to be within the right-open interval from `0.2` until, but not including, `0.25` is exactly 5 %.

This property makes it easy to leverage Random\Randomizer::nextFloat to generate a random boolean with a given chance by checking if the returned float is *less than* a given chance.

> [!NOTE]
> The domain of the returnable floats of Random\Randomizer::nextFloat is identical to that of `Randomizer::getFloat(0.0, 1.0, IntervalBoundary::ClosedOpen)`.
>
> The internal implementation of Random\Randomizer::nextFloat is more efficient.

> [!CAUTION]
> Scaling the return value to a different interval using multiplication or addition (a so-called affine transformation) might result in a bias in the resulting value as floats are not equally dense across the number line. As not all values can be exactly represented by a float, the result of the affine transformation might also result in values outside of the requested interval due to implicit rounding. An [in-depth explanation](#random-randomizer.getfloat.affine-transformation) of the problems with the affine transformation is given in the documentation for Random\Randomizer::getFloat.
>
> Use Random\Randomizer::getFloat to generate a random float within an arbitrary interval. Use Random\Randomizer::getInt to generate a random integer within an arbitrary interval.

# Parameters

# Return Values

A uniformly selected, equidistributed float from the right-open (`IntervalBoundary::ClosedOpen`) interval \[0.0, 1.0). `0.0` is a possible return value, `1.0` is not.

# Errors/Exceptions

# Examples

<div class="example">

<div class="title">

Random\Randomizer::nextFloat example

</div>

```
<?php
$r = new \Random\Randomizer();

// The resulting bool will be true with the given chance.
$chance = 0.5;

$bool = $r->nextFloat() < $chance;

echo ($bool ? "You won" : "You lost"), "\n";
?>

   
```

    You won

       

</div>

<div class="example">

<div class="title">

Incorrect scaling using an affine transformation

</div>

```
<?php
final class MaxEngine implements Random\Engine {
    public function generate(): string {
        return "\xff";
    }
}

$randomizer = new \Random\Randomizer(new MaxEngine);

$min = 3.5;
$max = 4.5;

// DO NOT DO THIS:
//
// This will output 4.5, despite nextFloat() sampling from
// a right-open interval, which will never return 1.
printf("Wrong scaling: %.17g", $randomizer->nextFloat() * ($max - $min) + $min);

// Correct:
// $randomizer->getFloat($min, $max, \Random\IntervalBoundary::ClosedOpen);
?>

   
```

    Wrong scaling: 4.5

       

</div>

# See Also

Random\Randomizer::getFloat
