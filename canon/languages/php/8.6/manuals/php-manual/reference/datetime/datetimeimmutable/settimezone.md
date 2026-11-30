<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeimmutable/settimezone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeImmutable::setTimezone

Sets the time zone

# Description

    DateTimeImmutable DateTimeImmutable::setTimezone(DateTimeZone $timezone)

Returns a new DateTimeImmutable object with a new timezone set.

# Parameters

`timezone`  
A `DateTimeZone` object representing the desired time zone.

# Return Values

Returns a new modified `DateTimeImmutable` object for method chaining. The underlying point-in-time is not changed when calling this method.

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |

# Examples

<div class="example">

<div class="title">

`DateTimeImmutable::setTimeZone` example

</div>

```
<?php
$date = new DateTimeImmutable('2000-01-01', new DateTimeZone('Pacific/Nauru'));
echo $date->format('Y-m-d H:i:sP') . "\n";

$newDate = $date->setTimezone(new DateTimeZone('Pacific/Chatham'));
echo $newDate->format('Y-m-d H:i:sP') . "\n";
?>

   
```

    2000-01-01 00:00:00+12:00
    2000-01-01 01:45:00+13:45

       

</div>

# See Also

DateTimeImmutable::getTimezone

DateTimeZone::\_\_construct
