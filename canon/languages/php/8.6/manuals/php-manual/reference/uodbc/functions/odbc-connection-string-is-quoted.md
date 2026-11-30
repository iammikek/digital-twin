<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-connection-string-is-quoted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_connection_string_is_quoted

Determines if an ODBC connection string value is quoted

# Description

    bool odbc_connection_string_is_quoted(string $str)

Determines if a string is properly quoted for an ODBC connection string value. ODBC connection string quoting is performed using curly braces, and ending braces within a string must be escaped through repeating them twice, similar to SQL quoting.

# Parameters

`str`  
The string to check for quoting.

# Return Values

`true` if quoted properly, `false` if not.

# See Also

`odbc_connection_string_quote`, `odbc_connection_string_should_quote`
