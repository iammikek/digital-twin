<!-- Source: PHP Documentation, php/doc-en, reference/mbstring/functions/mb-ltrim.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mb_ltrim

Strip whitespace (or other characters) from the beginning of a string

# Description

    string mb_ltrim(string $string, [string $characters = null], [string $encoding = null])

Performs a multi-byte safe `ltrim` operation. Strip whitespace (or other characters) from the beginning of a string.

Without the second parameter, `mb_ltrim` will strip these characters:

# Parameters

`string`  
The input string.

`characters`  

`encoding`  

# Return Values

This function returns a string with whitespace stripped from the beginning of `string`.

# See Also

mb_trim

mb_rtrim

ltrim
