<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-field-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_field_name

Get the columnname

# Description

    string odbc_field_name(Odbc\Result $statement, int $field)

Gets the name of the field occupying the given column number in the given result object.

# Parameters

`statement`  
.

`field`  
The field number. Field numbering starts at 1.

# Return Values

Returns the field name as a string, or `false` on error.

# Changelog

| Version | Description |
|---------|-------------|
