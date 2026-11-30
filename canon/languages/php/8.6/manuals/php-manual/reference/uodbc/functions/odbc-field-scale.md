<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-field-scale.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_field_scale

Get the scale of a field

# Description

    int odbc_field_scale(Odbc\Result $statement, int $field)

Gets the scale of the field referenced by number in the given result identifier.

# Parameters

`statement`  
.

`field`  
The field number. Field numbering starts at 1.

# Return Values

Returns the field scale as an integer, or `false` on error.

# Changelog

| Version | Description |
|---------|-------------|
