<!-- Source: PHP Documentation, php/doc-en, reference/com/functions/variant-date-to-timestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant_date_to_timestamp

Converts a variant date/time value to Unix timestamp

# Description

    int variant_date_to_timestamp(variant $variant)

Converts `variant` from a `VT_DATE` (or similar) value into a Unix timestamp. This allows easier interoperability between the Unix-ish parts of PHP and COM.

# Parameters

`variant`  
The variant.

# Return Values

Returns a unix timestamp, or `null` on failure.

# See Also

`variant_date_from_timestamp`, `date`, `strftime`
