<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/absolute.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::absolute

Returns the absolute value of the duration

# Description

    Time\Duration Time\Duration::absolute()

Returns the absolute value of the duration, that is, a duration with the same Time\Duration::\$seconds and Time\Duration::\$nanoseconds values whose Time\Duration::\$negative property is `false`.

# Parameters

# Return Values

Returns a non-negative `Time\Duration` object.

# Examples

<div id="time-duration.absolute.example.basic" class="example">

<div class="title">

Time\Duration::absolute example

</div>

```
<?php
$difference = \Time\Duration::fromSeconds(10)->sub(\Time\Duration::fromSeconds(25));

var_dump($difference->negative);
var_dump($difference->absolute());

   
```

    bool(true)
    object(Time\Duration)#1 (3) {
      ["seconds"]=>
      int(15)
      ["nanoseconds"]=>
      int(0)
      ["negative"]=>
      bool(false)
    }

       

</div>

# See Also

Time\Duration::negate

Time\Duration::sub
