<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-shading-pattern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_shading_pattern

Creates a pattern based on a shading

# Description

    int ps_shading_pattern(resource $psdoc, int $shadingid, string $optlist)

Creates a pattern based on a shading, which has to be created before with `ps_shading`. Shading patterns can be used like regular patterns.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`shadingid`  
The identifier of a shading previously created with `ps_shading`.

`optlist`  
This argument is not currently used.

# Return Values

The identifier of the pattern .

# See Also

`ps_shading`, `ps_shfill`
