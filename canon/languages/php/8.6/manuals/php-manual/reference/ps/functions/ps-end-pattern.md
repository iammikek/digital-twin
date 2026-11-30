<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-end-pattern.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_end_pattern

End a pattern

# Description

    bool ps_end_pattern(resource $psdoc)

Ends a pattern which was started with `ps_begin_pattern`. Once a pattern has been ended, it can be used like a color to fill areas.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

# Return Values

# See Also

`ps_begin_pattern`
