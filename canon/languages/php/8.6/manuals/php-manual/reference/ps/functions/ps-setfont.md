<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-setfont.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_setfont

Sets font to use for following output

# Description

    bool ps_setfont(resource $psdoc, int $fontid, float $size)

Sets a font, which has to be loaded before with `ps_findfont`. Outputting text without setting a font results in an error.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`fontid`  
The font identifier as returned by `ps_findfont`.

`size`  
The size of the font.

# Return Values

# See Also

`ps_findfont`, `ps_set_text_pos` for an example.
