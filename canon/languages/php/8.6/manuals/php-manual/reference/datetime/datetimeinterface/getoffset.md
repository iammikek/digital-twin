<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimeinterface/getoffset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeInterface::getOffset

DateTimeImmutable::getOffset

DateTime::getOffset

date_offset_get

Returns the timezone offset

# Description

    int DateTimeInterface::getOffset()

    int DateTimeImmutable::getOffset()

    int DateTime::getOffset()

    int date_offset_get(DateTimeInterface $object)

Returns the timezone offset.

# Parameters

# Return Values

Returns the timezone offset in seconds from UTC on success.

# Errors/Exceptions

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | A DateObjectError is now thrown if the object has not been correctly initialized; previously, an Error was thrown. |

# Examples

<div class="example">

<div class="title">

`DateTime::getOffset` example

</div>

```
<?php
$winter = new DateTimeImmutable('2010-12-21', new DateTimeZone('America/New_York'));
$summer = new DateTimeImmutable('2008-06-21', new DateTimeZone('America/New_York'));

echo $winter->getOffset() . "\n";
echo $summer->getOffset() . "\n";

   
```

    -18000
    -14400

       

```
<?php
$winter = date_create('2010-12-21', timezone_open('America/New_York'));
$summer = date_create('2008-06-21', timezone_open('America/New_York'));

echo date_offset_get($winter) . "\n";
echo date_offset_get($summer) . "\n";

   
```

    -18000
    -14400

       

Note: -18000 = -5 hours, -14400 = -4 hours.

</div>
