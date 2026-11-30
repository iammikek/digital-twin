<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-show-xy.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_show_xy

Output text at given position

# Description

    bool ps_show_xy(resource $psdoc, string $text, float $x, float $y)

Output a text at the given text position.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`text`  
The text to be output.

`x`  
x-coordinate of the lower left corner of the box surrounding the text.

`y`  
y-coordinate of the lower left corner of the box surrounding the text.

# Return Values

# See Also

`ps_continue_text`, `ps_show`
