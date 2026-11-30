<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/pushdefs.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::pushDefs

Indicates that following commands create named elements for early processing

# Description

    bool ImagickDraw::pushDefs()

Indicates that commands up to a terminating ImagickDraw::popDefs command create named elements (e.g. clip-paths, textures, etc.) which may safely be processed earlier for the sake of efficiency.

# Return Values
