<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-num-fields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_num_fields

Number of columns in a result

# Description

    int odbc_num_fields(Odbc\Result $statement)

Gets the number of fields (columns) in an ODBC result.

# Parameters

`statement`  
returned by `odbc_exec`.

# Return Values

Returns the number of fields, or -1 on error.

# Changelog

| Version | Description |
|---------|-------------|
