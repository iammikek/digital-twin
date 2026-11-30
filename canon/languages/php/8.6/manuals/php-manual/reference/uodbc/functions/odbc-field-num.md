<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-field-num.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_field_num

Return column number

# Description

    int odbc_field_num(Odbc\Result $statement, string $field)

Gets the number of the column slot that corresponds to the named field in the given result object.

# Parameters

`statement`  
.

`field`  
The field name.

# Return Values

Returns the field number as an integer, or `false` on error. Field numbering starts at 1.

# Changelog

| Version | Description |
|---------|-------------|
