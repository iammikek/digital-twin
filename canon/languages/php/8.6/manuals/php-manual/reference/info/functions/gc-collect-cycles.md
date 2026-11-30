<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/gc-collect-cycles.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gc_collect_cycles

Forces collection of any existing garbage cycles

# Description

    int gc_collect_cycles()

Forces collection of any existing garbage cycles.

# Parameters

# Return Values

Returns number of collected cycles.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The return value no longer includes strings and resources that were indirectly collected through cycles. |

# See Also

[Garbage Collection](#features.gc)
