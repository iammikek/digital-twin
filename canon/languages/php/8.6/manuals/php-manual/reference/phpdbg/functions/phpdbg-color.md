<!-- Source: PHP Documentation, php/doc-en, reference/phpdbg/functions/phpdbg-color.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

phpdbg_color

Sets the color of certain elements

# Description

    void phpdbg_color(int $element, string $color)

Set the `color` of the given `element`.

# Parameters

`element`  
One of the `PHPDBG_COLOR_*` constants.

`color`  
The name of the color. One of `white`, `red`, `green`, `yellow`, `blue`, `purple`, `cyan` or `black`, optionally with either a trailing `-bold` or `-underline`, for instance, `white-bold` or `green-underline`.

# Return Values

# See Also

phpdbg_prompt
