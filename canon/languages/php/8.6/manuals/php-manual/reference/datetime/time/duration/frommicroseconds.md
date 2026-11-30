<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/frommicroseconds.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::fromMicroseconds

Creates a duration from a number of microseconds

# Description

    Time\Duration Time\Duration::fromMicroseconds(int $microseconds)

Creates a non-negative duration of `microseconds` microseconds. The value is normalized into whole seconds and nanoseconds, see the Time\Duration::\$seconds and Time\Duration::\$nanoseconds properties.

# Parameters

`microseconds`  
The number of microseconds. Must be greater than or equal to `0`.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

- If `microseconds` is negative, a ValueError is thrown.

# Examples

<div id="time-duration.frommicroseconds.example.basic" class="example">

<div class="title">

Time\Duration::fromMicroseconds example

</div>

```
<?php
var_dump(\Time\Duration::fromMicroseconds(1_500_000));

   
```

    object(Time\Duration)#1 (3) {
      ["seconds"]=>
      int(1)
      ["nanoseconds"]=>
      int(500000000)
      ["negative"]=>
      bool(false)
    }

       

</div>

# See Also

Time\Duration::fromSeconds

Time\Duration::fromNanoseconds

Time\Duration::fromMilliseconds
