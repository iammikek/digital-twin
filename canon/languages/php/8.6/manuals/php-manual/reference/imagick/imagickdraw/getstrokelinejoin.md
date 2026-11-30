<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/getstrokelinejoin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::getStrokeLineJoin

Returns the shape to be used at the corners of paths when they are stroked

# Description

    int ImagickDraw::getStrokeLineJoin()

Returns the shape to be used at the corners of paths (or other vector shapes) when they are stroked.

# Return Values

Returns a [LINEJOIN](#imagick.constants.linejoin) constant (`imagick::LINEJOIN_*`), or 0 if stroke line join is not set.
