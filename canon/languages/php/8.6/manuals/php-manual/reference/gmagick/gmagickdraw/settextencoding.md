<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagickdraw/settextencoding.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GmagickDraw::settextencoding

Specifies the text code set

# Description

    GmagickDraw GmagickDraw::settextencoding(string $encoding)

Specifies the code set to use for text annotations. The only character encoding which may be specified at this time is "UTF-8" for representing Unicode as a sequence of bytes. Specify an empty string to set text encoding to the system's default. Successful text annotation using Unicode may require fonts designed to support Unicode.

# Parameters

`encoding`  
Character string specifying text encoding

# Return Values

The `GmagickDraw` object.
