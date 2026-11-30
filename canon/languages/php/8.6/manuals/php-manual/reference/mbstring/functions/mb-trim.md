<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-trim.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_trim

Strip whitespace (or other characters) from the beginning and end of a string

# Description

    string mb_trim(string $string, [string $characters = null], [string $encoding = null])

Performs a multi-byte safe `trim` operation, and returns a string with whitespace stripped from the beginning and end of `string`. Without the second parameter, `mb_trim` will strip these characters:

# Parameters

`string`  
The `string` that will be trimmed.

`characters`  

`encoding`  

# Return Values

The trimmed string.

# See Also

mb_ltrim

mb_rtrim

trim
