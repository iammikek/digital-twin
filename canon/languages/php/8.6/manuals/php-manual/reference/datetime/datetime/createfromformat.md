<!-- Source: PHP Documentation, php/doc-en, reference/datetime/datetime/createfromformat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DateTime::createFromFormat

date_create_from_format

Parses a time string according to a specified format

# Description

    DateTime DateTime::createFromFormat(string $format, string $datetime, [DateTimeZone $timezone = null])

    DateTime date_create_from_format(string $format, string $datetime, [DateTimeZone $timezone = null])

Returns a new DateTime object representing the date and time specified by the `datetime` string, which was formatted in the given `format`.

Like DateTimeImmutable::createFromFormat and `date_create_immutable_from_format`, respectively, but creates a `DateTime` object.

This method, including parameters, examples, and considerations are documented on the [DateTimeImmutable::createFromFormat](#datetimeimmutable.createfromformat) page.

# Parameters

See [DateTimeImmutable::createFromFormat](#datetimeimmutable.createfromformat).

# Return Values

Returns a new DateTime instance.

# Errors/Exceptions

This method throws ValueError when the `datetime` contains NULL-bytes.

# Changelog

| Version | Description |
|----|----|
| 8.0.21, 8.1.8, 8.2.0 | Now throws ValueError when NULL-bytes are passed into `datetime`, which previously was silently ignored. |

# Examples

For an extensive set of examples, see [DateTimeImmutable::createFromFormat](#datetimeimmutable.createfromformat).

# See Also

DateTimeImmutable::createFromFormat
