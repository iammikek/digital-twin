<!-- Source: PHP Documentation, php/doc-en, reference/gmagick/gmagick/compositeimage.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Gmagick::compositeimage

Composite one image onto another

# Description

    Gmagick Gmagick::compositeimage(Gmagick $source, int $COMPOSE, int $x, int $y)

Composite one image onto another at the specified offset.

# Parameters

`source`  
`Gmagick` object which holds the composite image.

`COMPOSE`  
Composite operator.

`x`  
The column offset of the composited image.

`y`  
The row offset of the composited image.

# Return Values

The `Gmagick` object with compositions.

# Errors/Exceptions
