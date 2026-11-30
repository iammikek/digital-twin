<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/getstrokemiterlimit.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::getStrokeMiterLimit

Returns the stroke miter limit

# Description

    int ImagickDraw::getStrokeMiterLimit()

Returns the miter limit. When two line segments meet at a sharp angle and miter joins have been specified for 'lineJoin', it is possible for the miter to extend far beyond the thickness of the line stroking the path. The 'miterLimit' imposes a limit on the ratio of the miter length to the 'lineWidth'.

# Return Values

Returns an int describing the miter limit and 0 if no miter limit is set.
