<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/sub.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::sub

Subtracts a duration

# Description

    Time\Duration Time\Duration::sub(Time\Duration $duration)

Returns the difference between this duration and `duration`. The signs of both durations are taken into account, so subtracting a negative duration lengthens a positive one. If `duration` is longer than this duration, the result is negative.

# Parameters

`duration`  
The duration to subtract.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

# Examples

<div id="time-duration.sub.example.basic" class="example">

<div class="title">

Time\Duration::sub example

</div>

```
<?php
var_dump(\Time\Duration::fromSeconds(10)->sub(\Time\Duration::fromMilliseconds(2500)));

// Subtracting a larger duration results in a negative duration.
var_dump(\Time\Duration::fromSeconds(1)->sub(\Time\Duration::fromSeconds(3)));

   
```

    object(Time\Duration)#3 (3) {
      ["seconds"]=>
      int(7)
      ["nanoseconds"]=>
      int(500000000)
      ["negative"]=>
      bool(false)
    }
    object(Time\Duration)#1 (3) {
      ["seconds"]=>
      int(2)
      ["nanoseconds"]=>
      int(0)
      ["negative"]=>
      bool(true)
    }

       

</div>

# See Also

Time\Duration::add

Time\Duration::negate

Time\Duration::absolute
