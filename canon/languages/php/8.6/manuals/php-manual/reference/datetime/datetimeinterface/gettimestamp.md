<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeinterface/gettimestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeInterface::getTimestamp

DateTimeImmutable::getTimestamp

DateTime::getTimestamp

date_timestamp_get

Gets the Unix timestamp

# Description

    int DateTimeInterface::getTimestamp()

    int DateTimeImmutable::getTimestamp()

    int DateTime::getTimestamp()

    int date_timestamp_get(DateTimeInterface $object)

Gets the Unix timestamp.

# Parameters

# Return Values

Returns the Unix timestamp representing the date.

# Errors/Exceptions

If the timestamp cannot be represented as `int`, a DateRangeError is thrown. Prior to PHP 8.3.0, a ValueError is thrown. And, prior to PHP 8.0.0, `false` was returned in this case. Still, the timestamp can be retrieved as `string` by using DateTimeInterface::format with the `U` format.

# Changelog

| Version | Description                                          |
|---------|------------------------------------------------------|
| 8.3.0   | The out-of-range exception is now DateRangeError.    |
| 8.0.0   | These functions no longer return `false` on failure. |

# Examples

<div class="example">

<div class="title">

`DateTime::getTimestamp` example

</div>

```
<?php
$date = new DateTimeImmutable();
echo $date->getTimestamp();

   
```

    1272509157

       

```
<?php
$date = date_create();
echo date_timestamp_get($date);

   
```

    1272509157

       

</div>

If you need to retrieve the timestamp with millisecond or microsecond resolution, then you can use the `DateTimeInterface::format` function.

<div class="example">

<div class="title">

Retrieving timestamp with milli and microsecond resolution

</div>

```
<?php
$date = new DateTimeImmutable();
$milli = (int) $date->format('Uv'); // Timestamp in milliseconds
$micro = (int) $date->format('Uu'); // Timestamp in microseconds

echo $milli, "\n", $micro, "\n";

   
```

    1674057635586
    1674057635586918

       

</div>

# See Also

DateTime::setTimestamp

DateTimeImmutable::setTimestamp

DateTimeInterface::format

DateTimeInterface::getMicrosecond
