<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/settimezone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::setTimezone

date_timezone_set

Sets the time zone for the DateTime object

# Description

    DateTime DateTime::setTimezone(DateTimeZone $timezone)

    DateTime date_timezone_set(DateTime $object, DateTimeZone $timezone)

Sets a new timezone for a `DateTime` `object`.

Like DateTimeImmutable::setTimezone but works with `DateTime`.

The procedural version takes the `DateTime` object as its first argument.

# Parameters

`timezone`  
A `DateTimeZone` object representing the desired time zone.

# Return Values

Returns the `DateTime` object for method chaining. The underlying point-in-time is not changed when calling this method.

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |

# Examples

<div class="example">

<div class="title">

`DateTime::setTimeZone` example

</div>

```
<?php
$date = new DateTime('2000-01-01', new DateTimeZone('Pacific/Nauru'));
echo $date->format('Y-m-d H:i:sP') . "\n";

$date->setTimezone(new DateTimeZone('Pacific/Chatham'));
echo $date->format('Y-m-d H:i:sP') . "\n";

   
```

    2000-01-01 00:00:00+12:00
    2000-01-01 01:45:00+13:45

       

```
<?php
$date = date_create('2000-01-01', timezone_open('Pacific/Nauru'));
echo date_format($date, 'Y-m-d H:i:sP') . "\n";

date_timezone_set($date, timezone_open('Pacific/Chatham'));
echo date_format($date, 'Y-m-d H:i:sP') . "\n";

   
```

    2000-01-01 00:00:00+12:00
    2000-01-01 01:45:00+13:45

       

</div>

# See Also

DateTimeImmutable::setTimezone

DateTime::getTimezone

DateTimeZone::\_\_construct
