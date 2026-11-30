<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/fromnanoseconds.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::fromNanoseconds

Creates a duration from a number of nanoseconds

# Description

    Time\Duration Time\Duration::fromNanoseconds(int $nanoseconds)

Creates a non-negative duration of `nanoseconds` nanoseconds. The value is normalized into whole seconds and nanoseconds, see the Time\Duration::\$seconds and Time\Duration::\$nanoseconds properties.

# Parameters

`nanoseconds`  
The number of nanoseconds. Must be greater than or equal to `0`.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

- If `nanoseconds` is negative, a ValueError is thrown.

# Examples

<div id="time-duration.fromnanoseconds.example.basic" class="example">

<div class="title">

Time\Duration::fromNanoseconds example

</div>

```
<?php
var_dump(\Time\Duration::fromNanoseconds(1_500_000_000));

   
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

<div id="time-duration.fromnanoseconds.example.hrtime" class="example">

<div class="title">

Measuring elapsed time with `hrtime`

</div>

```
<?php
$start = hrtime(true);
usleep(1000);
$elapsed = \Time\Duration::fromNanoseconds(hrtime(true) - $start);

var_dump($elapsed);

   
```

    object(Time\Duration)#1 (3) {
      ["seconds"]=>
      int(0)
      ["nanoseconds"]=>
      int(1062541)
      ["negative"]=>
      bool(false)
    }

       

</div>

# See Also

Time\Duration::fromSeconds

Time\Duration::fromMicroseconds

Time\Duration::fromMilliseconds

hrtime
