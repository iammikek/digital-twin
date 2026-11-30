<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-field-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_field_type

Datatype of a field

# Description

    string odbc_field_type(Odbc\Result $statement, int $field)

Gets the SQL type of the field referenced by number in the given result identifier.

# Parameters

`statement`  
.

`field`  
The field number. Field numbering starts at 1.

# Return Values

Returns the field type as a string, or `false` on error.

# Changelog

| Version | Description |
|---------|-------------|
