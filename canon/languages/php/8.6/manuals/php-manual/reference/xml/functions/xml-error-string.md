<!-- Source: PHP Documentation, php/doc-en, reference/xml/functions/xml-error-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xml_error_string

Get XML parser error string

# Description

    string xml_error_string(int $error_code)

Gets the XML parser error string associated with the given `error_code`.

# Parameters

`error_code`  
An error code from `xml_get_error_code`.

# Return Values

Returns a string with a textual description of the error `error_code`, or `null` or `"Unknown"` if no description was found.

# See Also

`xml_get_error_code`
