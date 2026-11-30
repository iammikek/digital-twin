<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetimezone/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTimeZone::\_\_construct

timezone_open

Creates new DateTimeZone object

# Description

<div data-wrapper="1" role="DateTimeZone">

public

</div>

<div data-wrapper="1" role="DateTimeZone">

DateTimeZone::\_\_construct

</div>

<div data-wrapper="1" role="DateTimeZone">

string

</div>

<div data-wrapper="1" role="DateTimeZone">

timezone

</div>

    DateTimeZone timezone_open(string $timezone)

Creates a new DateTimeZone object.

A DateTimeZone object provides access to three different types of timezone rules: UTC offset (type `1`), timezone abbreviation (type `2`), and [timezone identifiers](#timezones) as published in the IANA timezone database (type `3`).

The DateTimeZone object can be attached to `DateTime` and `DateTimeImmutable` objects to be able to render the timezone encapsulated by these objects in a local timezone.

# Parameters

`timezone`  
One of the supported [timezone names](#timezones), an offset value (+0200), or a timezone abbreviation (BST).

# Return Values

Returns `DateTimeZone` on success.

# Errors/Exceptions

This method throws DateInvalidTimeZoneException if the timezone supplied is not recognised as a valid timezone. Prior to PHP 8.3, this was an Exception instead.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Invalid values now return a DateInvalidTimeZoneException instead of a generic Exception. |

# Examples

<div class="example">

<div class="title">

Creating and attaching DateTimeZone to a DateTimeImmutable

</div>

```
<?php
$d = new DateTimeImmutable("2022-06-02 15:44:48 UTC");

$timezones = [ 'Europe/London', 'GMT+04:45', '-06:00', 'CEST' ];

foreach ($timezones as $tz) {
    $tzo = new DateTimeZone($tz);

    $local = $d->setTimezone($tzo);
    echo $local->format(DateTimeInterface::RFC2822 . ' — e') . "\n";
}

    
```

    Thu, 02 Jun 2022 16:44:48 +0100 — Europe/London
    Thu, 02 Jun 2022 20:29:48 +0445 — +04:45
    Thu, 02 Jun 2022 09:44:48 -0600 — -06:00
    Thu, 02 Jun 2022 17:44:48 +0200 — CEST

        

</div>

<div class="example">

<div class="title">

Catching errors when instantiating `DateTimeZone`

</div>

```
<?php
// Error handling by catching exceptions
$timezones = array('Europe/London', 'Mars/Phobos', 'Jupiter/Europa');

foreach ($timezones as $tz) {
    try {
        $mars = new DateTimeZone($tz);
        echo $mars->getName() . "\n";
    } catch(Exception $e) {
        echo $e->getMessage() . "\n";
    }
}

    
```

    Europe/London
    DateTimeZone::__construct() [datetimezone.--construct]: Unknown or bad timezone (Mars/Phobos)
    DateTimeZone::__construct() [datetimezone.--construct]: Unknown or bad timezone (Jupiter/Europa)

        

</div>
