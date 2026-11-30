<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/frommilliseconds.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::fromMilliseconds

Creates a duration from a number of milliseconds

# Description

    Time\Duration Time\Duration::fromMilliseconds(int $milliseconds)

Creates a non-negative duration of `milliseconds` milliseconds. The value is normalized into whole seconds and nanoseconds, see the Time\Duration::\$seconds and Time\Duration::\$nanoseconds properties.

# Parameters

`milliseconds`  
The number of milliseconds. Must be greater than or equal to `0`.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

- If `milliseconds` is negative, a ValueError is thrown.

# Examples

<div id="time-duration.frommilliseconds.example.basic" class="example">

<div class="title">

Time\Duration::fromMilliseconds example

</div>

```
<?php
var_dump(\Time\Duration::fromMilliseconds(2500));

   
```

    object(Time\Duration)#1 (3) {
      ["seconds"]=>
      int(2)
      ["nanoseconds"]=>
      int(500000000)
      ["negative"]=>
      bool(false)
    }

       

</div>

# See Also

Time\Duration::fromSeconds

Time\Duration::fromMicroseconds

Time\Duration::fromMinutes
