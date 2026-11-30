<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/getstrokeantialias.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::getStrokeAntialias

Returns the current stroke antialias setting

# Description

    bool ImagickDraw::getStrokeAntialias()

Returns the current stroke antialias setting. Stroked outlines are antialiased by default. When antialiasing is disabled stroked pixels are thresholded to determine if the stroke color or underlying canvas color should be used.

# Return Values

Returns `true` if antialiasing is on and `false` if it is off.
