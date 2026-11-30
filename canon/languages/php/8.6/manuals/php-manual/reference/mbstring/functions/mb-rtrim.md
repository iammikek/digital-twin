<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-rtrim.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_rtrim

Strip whitespace (or other characters) from the end of a string

# Description

    string mb_rtrim(string $string, [string $characters = null], [string $encoding = null])

Performs a multi-byte safe `rtrim` operation, and returns a string with whitespace (or other characters) stripped from the end of `string`.

Without the second parameter, `mb_rtrim` will strip these characters:

# Parameters

`string`  
The input string.

`characters`  

`encoding`  

# Return Values

Returns the modified string.

# See Also

mb_trim

mb_ltrim

rtrim
