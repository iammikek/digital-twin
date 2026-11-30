<!-- Source: PHP Documentation, php/doc-en, reference/ev/ev/depth.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ev::depth

Returns recursion depth

# Description

    int Ev::depth()

The number of times Ev::run was entered minus the number of times Ev::run was exited normally, in other words, the recursion depth. Outside Ev::run, this number is `0`. In a callback, this number is `1`, unless Ev::run was invoked recursively (or from another thread), in which case it is higher.

# Parameters

# Return Values

`ev_depth` returns recursion depth of the default loop.

# See Also

Ev::iteration
