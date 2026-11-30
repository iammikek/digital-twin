<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/settimestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::setTimestamp

Sets the date and time based on a Unix timestamp

# Description

    DateTimeImmutable DateTimeImmutable::setTimestamp(int $timestamp)

Returns a new `DateTimeImmutable` object constructed from the old one, with the date and time set based on an Unix timestamp.

# Parameters

`timestamp`  
Unix timestamp representing the date. Setting timestamps outside the range of `int` is possible by using DateTimeImmutable::modify with the `@` format.

# Return Values

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |

# Examples

<div class="example">

<div class="title">

`DateTimeImmutable::setTimestamp` example

</div>

```
<?php
$date = new DateTimeImmutable();
echo $date->format('U = Y-m-d H:i:s') . "\n";

$newDate = $date->setTimestamp(1171502725);
echo $newDate->format('U = Y-m-d H:i:s') . "\n";

   
```

    1272508903 = 2010-04-28 22:41:43
    1171502725 = 2007-02-14 20:25:25

       

</div>

# See Also

DateTimeImmutable::getTimestamp

DateTimeImmutable::setMicrosecond
