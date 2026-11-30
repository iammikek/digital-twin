<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-show2.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_show2

Output a text at current position

# Description

    bool ps_show2(resource $psdoc, string $text, int $len)

Output text at the current position. Do not print more than `len` characters.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`text`  
The text to be output.

`len`  
The maximum number of characters to print.

# Return Values
