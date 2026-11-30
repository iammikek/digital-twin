<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/compare.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::compare

Compares two durations

# Description

    int Time\Duration::compare(Time\Duration $a, Time\Duration $b)

Compares the durations `a` and `b`, taking their signs into account. The return value is suitable as the result of a callback for `usort`.

The same ordering is used by the [comparison operators](#language.operators.comparison) when both operands are `Time\Duration` objects.

# Parameters

`a`  
The first duration.

`b`  
The second duration.

# Return Values

Returns a value less than `0` if `a` is shorter than `b`, a value greater than `0` if `a` is longer than `b`, and `0` if both durations are equal. No particular meaning can be reliably inferred from the value aside from its sign. Negative durations are always smaller than positive ones.

# Examples

<div id="time-duration.compare.example.basic" class="example">

<div class="title">

Time\Duration::compare example

</div>

```
<?php
$oneSecond = \Time\Duration::fromSeconds(1);
$oneAndAHalfSeconds = \Time\Duration::fromMilliseconds(1500);
$billionNanoseconds = \Time\Duration::fromNanoseconds(1_000_000_000);

var_dump(\Time\Duration::compare($oneSecond, $oneAndAHalfSeconds) < 0);
var_dump(\Time\Duration::compare($oneAndAHalfSeconds, $oneSecond) > 0);
var_dump(\Time\Duration::compare($oneSecond, $billionNanoseconds) === 0);

// Negative durations are smaller than positive ones.
var_dump(\Time\Duration::compare($oneSecond->negate(), $oneSecond) < 0);

   
```

    bool(true)
    bool(true)
    bool(true)
    bool(true)

       

</div>

<div id="time-duration.compare.example.usort" class="example">

<div class="title">

Sorting durations with Time\Duration::compare

</div>

```
<?php
$durations = [
    \Time\Duration::fromMinutes(2),
    \Time\Duration::fromMilliseconds(250),
    \Time\Duration::fromSeconds(5),
];

usort($durations, \Time\Duration::compare(...));

foreach ($durations as $duration) {
    printf("%d.%09d\n", $duration->seconds, $duration->nanoseconds);
}

   
```

    0.250000000
    5.000000000
    120.000000000

       

</div>

# See Also

Comparison Operators

usort
