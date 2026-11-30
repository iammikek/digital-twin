<!-- Source: PHP Documentation, php/doc-en, reference/uodbc/functions/odbc-connection-string-should-quote.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

odbc_connection_string_should_quote

Determines if an ODBC connection string value should be quoted

# Description

    bool odbc_connection_string_should_quote(string $str)

Determines if a string needs to be quoted for an ODBC connection string value; that is, if it contains special characters.

Note that this does not check if the string is already quoted; an already quoted string will contain characters that will make this function return true. You should call `odbc_connection_string_is_quoted` to check.

# Parameters

`str`  
The string to check for.

# Return Values

`true` if the string should be quoted; `false` otherwise.

# See Also

`odbc_connection_string_quote`, `odbc_connection_string_is_quoted`
