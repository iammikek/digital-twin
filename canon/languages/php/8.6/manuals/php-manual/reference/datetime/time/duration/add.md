<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/add.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::add

Adds a duration

# Description

    Time\Duration Time\Duration::add(Time\Duration $duration)

Returns the sum of this duration and `duration`. The signs of both durations are taken into account, so adding a negative duration shortens a positive one.

# Parameters

`duration`  
The duration to add.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

# Examples

<div id="time-duration.add.example.basic" class="example">

<div class="title">

Time\Duration::add example

</div>

```
<?php
$total = \Time\Duration::fromMinutes(1)
    ->add(\Time\Duration::fromSeconds(30))
    ->add(\Time\Duration::fromMilliseconds(500));

var_dump($total);

// Adding a negative duration subtracts it.
$result = \Time\Duration::fromSeconds(10)
    ->add(\Time\Duration::fromSeconds(4)->negate());

var_dump($result->seconds);

   
```

    object(Time\Duration)#2 (3) {
      ["seconds"]=>
      int(90)
      ["nanoseconds"]=>
      int(500000000)
      ["negative"]=>
      bool(false)
    }
    int(6)

       

</div>

# See Also

Time\Duration::sub

Time\Duration::multiplyBy
