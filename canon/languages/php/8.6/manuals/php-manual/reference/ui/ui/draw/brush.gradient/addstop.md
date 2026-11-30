<!-- Source: PHP Documentation, php/doc-en, reference/ui/ui/draw/brush.gradient/addstop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

UI\Draw\Brush\Gradient::addStop

Stop Manipulation

# Description

    int UI\Draw\Brush\Gradient::addStop(float $position, UI\Draw\Color $color)

    int UI\Draw\Brush\Gradient::addStop(float $position, int $color)

Shall add a stop of the given color at the given position

# Parameters

`position`  
The position for the new stop

`color`  
The color for the new stop, may be UI\Draw\Color or RRGGBBAA

# Return Values

Total number of stops
