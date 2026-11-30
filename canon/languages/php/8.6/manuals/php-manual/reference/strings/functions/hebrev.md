<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/hebrev.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

hebrev

Convert logical Hebrew text to visual text

# Description

    string hebrev(string $string, [int $max_chars_per_line = 0])

Converts logical Hebrew text to visual text.

The function tries to avoid breaking words.

# Parameters

`string`  
A Hebrew input string.

`max_chars_per_line`  
This optional parameter indicates maximum number of characters per line that will be returned.

# Return Values

Returns the visual string.

# See Also

`hebrevc`
