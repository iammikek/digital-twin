<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/pathcurvetoquadraticbezierrelative.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::pathCurveToQuadraticBezierRelative

Draws a quadratic Bezier curve

# Description

    bool ImagickDraw::pathCurveToQuadraticBezierRelative(float $x1, float $y1, float $x_end, float $y)

Draws a quadratic Bezier curve from the current point to (x,y) using (x1,y1) as the control point using relative coordinates. At the end of the command, the new current point becomes the final (x,y) coordinate pair used in the polybezier.

# Parameters

`x1`  
starting x coordinate

`y1`  
starting y coordinate

`x_end`  
ending x coordinate

`y`  
ending y coordinate

# Return Values
