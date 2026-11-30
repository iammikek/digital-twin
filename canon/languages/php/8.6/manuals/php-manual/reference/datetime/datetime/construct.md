<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::\_\_construct

Returns new DateTime object

# Description

<div data-wrapper="1" role="DateTime">

public

</div>

<div data-wrapper="1" role="DateTime">

DateTime::\_\_construct

</div>

<div data-wrapper="1" role="DateTime">

string

</div>

<div data-wrapper="1" role="DateTime">

datetime

</div>

<div data-wrapper="1" role="DateTime">

"now"

</div>

<div data-wrapper="1" role="DateTime">

DateTimeZone

</div>

<div data-wrapper="1" role="DateTime">

null

</div>

<div data-wrapper="1" role="DateTime">

timezone

</div>

<div data-wrapper="1" role="DateTime">

null

</div>

Like DateTimeImmutable::\_\_construct but works with `DateTime`. Consider using the `DateTimeImmutable` and features instead.

Returns a new DateTime object.

# Parameters

`datetime`  
Enter `"now"` here to obtain the current time when using the `timezone` parameter.

`timezone`  
A `DateTimeZone` object representing the timezone of `datetime`.

If `timezone` is omitted or `null`, the current timezone will be used.

> [!NOTE]
> The `timezone` parameter and the current timezone are ignored when the `datetime` parameter either is a UNIX timestamp (e.g. `@946684800`) or specifies a timezone (e.g. `2010-01-28T15:00:00+02:00`).

# Return Values

Returns a new DateTime instance.

# Errors/Exceptions

If an invalid Date/Time string is passed, DateMalformedStringException is thrown. Previous to PHP 8.3, this was Exception.

# Changelog

| Version | Description |
|----|----|
| 8.3.0 | Now throws DateMalformedStringException if an invalid string is passed, instead of Exception. |

# See Also

DateTimeImmutable::\_\_construct
