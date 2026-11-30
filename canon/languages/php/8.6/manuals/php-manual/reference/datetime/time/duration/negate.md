<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/negate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::negate

Returns the duration with the opposite sign

# Description

    Time\Duration Time\Duration::negate()

Returns a duration of the same length with the opposite sign: a positive duration becomes negative, and a negative duration becomes positive. Negating a duration of zero returns a duration of zero, which is never negative.

# Parameters

# Return Values

Returns a new `Time\Duration` object.

# Examples

<div id="time-duration.negate.example.basic" class="example">

<div class="title">

Time\Duration::negate example

</div>

```
<?php
$duration = \Time\Duration::fromSeconds(30);

var_dump($duration->negate()->negative);
var_dump($duration->negate()->negate()->negative);

// A zero duration has no sign.
var_dump(\Time\Duration::fromSeconds(0)->negate()->negative);

   
```

    bool(true)
    bool(false)
    bool(false)

       

</div>

# See Also

Time\Duration::absolute

Time\Duration::sub
