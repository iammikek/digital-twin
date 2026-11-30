<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/createfromtimestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::createFromTimestamp

Creates an instance from a Unix timestamp

# Description

    static DateTimeImmutable::createFromTimestamp(int $timestamp)

Creates an instance from a Unix timestamp.

The timezone of the returned object is always the UTC offset `+00:00`, as with `new DateTimeImmutable('@' . $timestamp)`. The default timezone, as returned by `date_default_timezone_get`, is not used. To get the date and time in another timezone, call DateTimeImmutable::setTimezone on the returned object.

# Parameters

`timestamp`  
Unix timestamp representing the date. A `float` value is also accepted which allows for microsecond precision.

# Return Values

Returns a new `DateTimeImmutable` instance.

# Errors/Exceptions

If the `timestamp` is outside the range \[`PHP_INT_MIN`, `PHP_INT_MAX`\], a DateRangeError is thrown.

# Examples

<div id="datetimeimmutable.createfromtimestamp.example.basic" class="example">

<div class="title">

DateTimeImmutable::createFromTimestamp example

</div>

```
<?php
$date = DateTimeImmutable::createFromTimestamp(123.456789);
echo $date->format('Y-m-d H:i:s.u');
?>

   
```

    1970-01-01 00:02:03.456789

       

</div>

<div id="datetimeimmutable.createfromtimestamp.example.timezone" class="example">

<div class="title">

Converting the result to the default timezone

</div>

```
<?php
date_default_timezone_set('Europe/Amsterdam');

$date = DateTimeImmutable::createFromTimestamp(1700000000);
echo $date->format('Y-m-d H:i:s P e'), "\n";

$date = $date->setTimezone(new DateTimeZone(date_default_timezone_get()));
echo $date->format('Y-m-d H:i:s P e'), "\n";
?>

   
```

    2023-11-14 22:13:20 +00:00 +00:00
    2023-11-14 23:13:20 +01:00 Europe/Amsterdam

       

</div>
