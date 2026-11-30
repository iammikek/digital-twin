<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/fromhours.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::fromHours

Creates a duration from a number of hours

# Description

    Time\Duration Time\Duration::fromHours(int $hours)

Creates a non-negative duration of `hours` hours. The value is normalized into whole seconds and nanoseconds, see the Time\Duration::\$seconds and Time\Duration::\$nanoseconds properties.

# Parameters

`hours`  
The number of hours. Must be greater than or equal to `0`.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

- If `hours` is negative, a ValueError is thrown.

# Examples

<div id="time-duration.fromhours.example.basic" class="example">

<div class="title">

Time\Duration::fromHours example

</div>

```
<?php
var_dump(\Time\Duration::fromHours(24));

try {
    \Time\Duration::fromHours(PHP_INT_MAX);
} catch (\Time\TimeException $e) {
    echo $e->getMessage(), PHP_EOL;
}

   
```

    object(Time\Duration)#1 (3) {
      ["seconds"]=>
      int(86400)
      ["nanoseconds"]=>
      int(0)
      ["negative"]=>
      bool(false)
    }
    The maximum representable range is 9_223_372_035 seconds (roughly 292 years)

       

</div>

# See Also

Time\Duration::fromSeconds

Time\Duration::fromMinutes

Time\Duration::fromIso8601DurationString
