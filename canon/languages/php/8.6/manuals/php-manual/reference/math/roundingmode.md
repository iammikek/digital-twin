<!-- Source: PHP Documentation, php/doc-en, reference/math/roundingmode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The RoundingMode enum is used to specify how rounding should be performed for `round`, `bcround`, and BcMath\Number::round.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

RoundingMode

</div>

<div data-wrapper="1" role="enum">

HalfAwayFromZero

</div>

<div data-wrapper="1" role="enum">

Round to the nearest integer. If the decimal part is

</div>

<div data-wrapper="1" role="enum">

5

</div>

<div data-wrapper="1" role="enum">

, round to the integer with the larger absolute value.

</div>

<div data-wrapper="1" role="enum">

HalfTowardsZero

</div>

<div data-wrapper="1" role="enum">

Round to the nearest integer. If the decimal part is

</div>

<div data-wrapper="1" role="enum">

5

</div>

<div data-wrapper="1" role="enum">

, round to the integer with the smaller absolute value.

</div>

<div data-wrapper="1" role="enum">

HalfEven

</div>

<div data-wrapper="1" role="enum">

Round to the nearest integer. If the decimal part is

</div>

<div data-wrapper="1" role="enum">

5

</div>

<div data-wrapper="1" role="enum">

, round to the even integer.

</div>

<div data-wrapper="1" role="enum">

HalfOdd

</div>

<div data-wrapper="1" role="enum">

Round to the nearest integer. If the decimal part is

</div>

<div data-wrapper="1" role="enum">

5

</div>

<div data-wrapper="1" role="enum">

, round to the odd integer.

</div>

<div data-wrapper="1" role="enum">

TowardsZero

</div>

<div data-wrapper="1" role="enum">

Round to the nearest integer with a smaller or equal absolute value.

</div>

<div data-wrapper="1" role="enum">

AwayFromZero

</div>

<div data-wrapper="1" role="enum">

Round to the nearest integer with a greater or equal absolute value.

</div>

<div data-wrapper="1" role="enum">

NegativeInfinity

</div>

<div data-wrapper="1" role="enum">

Round to the largest integer that is smaller or equal.

</div>

<div data-wrapper="1" role="enum">

PositiveInfinity

</div>

<div data-wrapper="1" role="enum">

Round to the smallest integer that is greater or equal.

</div>
