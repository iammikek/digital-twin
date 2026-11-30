<!-- Source: PHP Documentation, php/doc-en, reference/ev/evstat/stat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EvStat::stat

Initiates the stat call

# Description

    bool EvStat::stat()

Initiates the stat call(updates internal cache). It stats(using `lstat`) the `path` specified in the watcher and sets to the values found.

# Parameters

# Return Values

Returns `true` if `path` exists. Otherwise `false`.

# See Also

EvStat::attr

EvStat::prev
