<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/fromminutes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::fromMinutes

Creates a duration from a number of minutes

# Description

    Time\Duration Time\Duration::fromMinutes(int $minutes)

Creates a non-negative duration of `minutes` minutes. The value is normalized into whole seconds and nanoseconds, see the Time\Duration::\$seconds and Time\Duration::\$nanoseconds properties.

# Parameters

`minutes`  
The number of minutes. Must be greater than or equal to `0`.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

- If `minutes` is negative, a ValueError is thrown.

# Examples

<div id="time-duration.fromminutes.example.basic" class="example">

<div class="title">

Time\Duration::fromMinutes example

</div>

```
<?php
var_dump(\Time\Duration::fromMinutes(90));

try {
    \Time\Duration::fromMinutes(-1);
} catch (ValueError $e) {
    echo $e->getMessage(), PHP_EOL;
}

   
```

    object(Time\Duration)#1 (3) {
      ["seconds"]=>
      int(5400)
      ["nanoseconds"]=>
      int(0)
      ["negative"]=>
      bool(false)
    }
    Time\Duration::fromMinutes(): Argument #1 ($minutes) must be greater than or equal to 0

       

</div>

# See Also

Time\Duration::fromSeconds

Time\Duration::fromHours

Time\Duration::fromIso8601DurationString
