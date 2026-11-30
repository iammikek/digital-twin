<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/divideby.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::divideBy

Divides the duration by an integer divisor

# Description

    Time\Duration Time\Duration::divideBy(int $divisor)

Returns a duration that is this duration divided by `divisor`. Any remaining fraction of a nanosecond is truncated, so the result is rounded towards zero. The sign of the duration is preserved.

# Parameters

`divisor`  
The divisor. Must be greater than `0`.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

- If `divisor` is negative, a ValueError is thrown.

- If `divisor` is `0`, a DivisionByZeroError is thrown.

# Examples

<div id="time-duration.divideby.example.basic" class="example">

<div class="title">

Time\Duration::divideBy example

</div>

```
<?php
// Fractions of a nanosecond are truncated.
var_dump(\Time\Duration::fromSeconds(10)->divideBy(3)->multiplyBy(3));

try {
    \Time\Duration::fromSeconds(10)->divideBy(0);
} catch (DivisionByZeroError $e) {
    echo $e->getMessage(), PHP_EOL;
}

   
```

    object(Time\Duration)#3 (3) {
      ["seconds"]=>
      int(9)
      ["nanoseconds"]=>
      int(999999999)
      ["negative"]=>
      bool(false)
    }
    Division by zero

       

</div>

# See Also

Time\Duration::multiplyBy

intdiv
