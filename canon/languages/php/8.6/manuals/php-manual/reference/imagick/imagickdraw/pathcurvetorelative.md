<!-- Source: PHP Documentation, php/doc-en, reference/imagick/imagickdraw/pathcurvetorelative.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ImagickDraw::pathCurveToRelative

Draws a cubic Bezier curve

# Description

    bool ImagickDraw::pathCurveToRelative(float $x1, float $y1, float $x2, float $y2, float $x, float $y)

Draws a cubic Bezier curve from the current point to (x,y) using (x1,y1) as the control point at the beginning of the curve and (x2,y2) as the control point at the end of the curve using relative coordinates. At the end of the command, the new current point becomes the final (x,y) coordinate pair used in the polybezier.

# Parameters

`x1`  
x coordinate of starting control point

`y1`  
y coordinate of starting control point

`x2`  
x coordinate of ending control point

`y2`  
y coordinate of ending control point

`x`  
ending x coordinate

`y`  
ending y coordinate

# Return Values
