<!-- Source: PHP Documentation, php/doc-en, reference/ps/functions/ps-setlinejoin.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ps_setlinejoin

Sets how contected lines are joined

# Description

    bool ps_setlinejoin(resource $psdoc, int $type)

Sets how lines are joined.

# Parameters

`psdoc`  
Resource identifier of the postscript file as returned by `ps_new`.

`type`  
The way lines are joined. Possible values are `PS_LINEJOIN_MITER`, `PS_LINEJOIN_ROUND`, or `PS_LINEJOIN_BEVEL`.

# Return Values

# See Also

`ps_setlinecap`, `ps_setlinewidth`, `ps_setmiterlimit`
