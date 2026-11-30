<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/multiplyby.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::multiplyBy

Multiplies the duration by an integer factor

# Description

    Time\Duration Time\Duration::multiplyBy(int $factor)

Returns a duration that is `factor` times as long as this duration. The sign of the duration is preserved.

# Parameters

`factor`  
The factor to multiply by. Must be greater than or equal to `0`; a factor of `0` results in a duration of zero.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

- If `factor` is negative, a ValueError is thrown.

# Examples

<div id="time-duration.multiplyby.example.basic" class="example">

<div class="title">

Time\Duration::multiplyBy example

</div>

```
<?php
var_dump(\Time\Duration::fromMilliseconds(1500)->multiplyBy(4));

try {
    \Time\Duration::fromHours(1)->multiplyBy(3_000_000);
} catch (\Time\TimeException $e) {
    echo $e->getMessage(), PHP_EOL;
}

   
```

    object(Time\Duration)#2 (3) {
      ["seconds"]=>
      int(6)
      ["nanoseconds"]=>
      int(0)
      ["negative"]=>
      bool(false)
    }
    The maximum representable range is 9_223_372_035 seconds (roughly 292 years)

       

</div>

# See Also

Time\Duration::divideBy

Time\Duration::add
