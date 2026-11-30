<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-date-from-timestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_date_from_timestamp

Returns a variant date representation of a Unix timestamp

# Description

    variant variant_date_from_timestamp(int $timestamp)

Converts `timestamp` from a unix timestamp value into a variant of type `VT_DATE`. This allows easier interopability between the unix-ish parts of PHP and COM.

# Parameters

`timestamp`  
A unix timestamp.

# Return Values

Returns a `VT_DATE` variant.

# See Also

`variant_date_to_timestamp`, `mktime`, `time`
