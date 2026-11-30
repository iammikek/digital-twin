<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-field-len.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_field_len

Get the length (precision) of a field

# Description

    int odbc_field_len(Odbc\Result $statement, int $field)

Gets the length of the field referenced by number in the given result identifier.

# Parameters

`statement`  
.

`field`  
The field number. Field numbering starts at 1.

# Return Values

Returns the field length, or `false` on error.

# Changelog

| Version | Description |
|---------|-------------|

# See Also

`odbc_field_scale` to get the scale of a floating point number
