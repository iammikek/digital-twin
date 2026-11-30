<!-- Source: PHP Documentation, php/doc-en, reference/datetime/time/duration/fromiso8601durationstring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Time\Duration::fromIso8601DurationString

Creates a duration from an ISO 8601 duration string

# Description

    Time\Duration Time\Duration::fromIso8601DurationString(string $specification)

Creates a non-negative duration from the time part of an [ISO 8601 duration specification](https://en.wikipedia.org/wiki/Iso8601#Durations), such as `PT1H30M`.

# Parameters

`specification`  
An ISO 8601 duration specification. The format starts with the letter `P`, for “period”, followed by the letter `T`, for “time”, and one or more integer values, each followed by a period designator:

| Period Designator | Description |
|-------------------|-------------|
| `H`               | hours       |
| `M`               | minutes     |
| `S`               | seconds     |

The designators must appear in this order, but each is optional. A value may exceed the natural range of its unit, so `PT90M` and `PT1H30M` describe the same duration.

The date designators `Y`, `M`, `W` and `D` are rejected, because years, months, weeks and days do not have a fixed length. Fractional values, such as `PT0.5S`, are not supported either.

# Return Values

Returns a new `Time\Duration` object.

# Errors/Exceptions

- If `specification` cannot be parsed as an ISO 8601 duration, a Time\TimeException is thrown.

- If `specification` contains a date designator (`Y`, `M`, `W` or `D`), a Time\TimeException is thrown.

- If `specification` is a date/time or a time interval rather than a duration, a Time\TimeException is thrown.

# Examples

<div id="time-duration.fromiso8601durationstring.example.basic" class="example">

<div class="title">

Time\Duration::fromIso8601DurationString example

</div>

```
<?php
var_dump(\Time\Duration::fromIso8601DurationString('PT1H30M'));

var_dump(\Time\Duration::fromIso8601DurationString('PT90S')->seconds);

try {
    \Time\Duration::fromIso8601DurationString('P1D');
} catch (\Time\TimeException $e) {
    echo $e->getMessage(), PHP_EOL;
}

try {
    \Time\Duration::fromIso8601DurationString('PT0.5S');
} catch (\Time\TimeException $e) {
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
    int(90)
    The ISO 8601 duration string may only contain the time (T) aspect
    The ISO 8601 duration string could not be parsed

       

</div>

# See Also

Time\Duration::fromSeconds

Time\Duration::fromHours
