<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-setgray.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_setgray

Sets gray value

# Description

    bool ps_setgray(resource $psdoc, float $gray)

Sets the gray value for all following drawing operations.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`gray`  
The value must be between 0 (white) and 1 (black).

# Return Values

# See Also

`ps_setcolor`
