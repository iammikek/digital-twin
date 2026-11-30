<!-- Source: PHP Documentation, php/doc-en, reference/calendar/functions/unixtojd.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

unixtojd

Convert Unix timestamp to Julian Day

# Description

    int unixtojd([int $timestamp = null])

Return the Julian Day for a Unix `timestamp` (seconds since 1.1.1970), or for the current day if no `timestamp` is given. Either way, the time is regarded as local time (not UTC).

# Parameters

`timestamp`  
A unix timestamp to convert.

# Return Values

A julian day number as integer, .

# Errors/Exceptions

Throws a ValueError if `timestamp` is negative.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Now throws a ValueError if `timestamp` is negative. Previously, `false` was returned. |
| 8.0.0 | `timestamp` is nullable now. |

# See Also

`jdtounix`
