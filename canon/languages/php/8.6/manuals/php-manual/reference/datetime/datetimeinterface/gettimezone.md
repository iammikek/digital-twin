<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeinterface/gettimezone.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeInterface::getTimezone

DateTimeImmutable::getTimezone

DateTime::getTimezone

date_timezone_get

Return time zone relative to given DateTime

# Description

    DateTimeZone DateTimeInterface::getTimezone()

    DateTimeZone DateTimeImmutable::getTimezone()

    DateTimeZone DateTime::getTimezone()

    DateTimeZone date_timezone_get(DateTimeInterface $object)

Return time zone relative to given DateTime.

# Parameters

# Return Values

Returns a `DateTimeZone` object on success .

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |

# Examples

<div class="example">

<div class="title">

`DateTime::getTimezone` example

</div>

```
<?php
$date = new DateTimeImmutable("now", new DateTimeZone('Europe/London'));
$tz = $date->getTimezone();
echo $tz->getName();

   
```

    Europe/London

       

```
<?php
$date = date_create("now", timezone_open('Europe/London'));
$tz = date_timezone_get($date);
echo timezone_name_get($tz);

   
```

    Europe/London

       

</div>

# See Also

DateTime::setTimezone
