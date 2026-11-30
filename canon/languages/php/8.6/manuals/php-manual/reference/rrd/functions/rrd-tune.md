<!-- Source: PHP Documentation, php/doc-en, reference/rrd/functions/rrd-tune.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rrd_tune

Tunes some RRD database file header options

# Description

    bool rrd_tune(string $filename, array $options)

Change some options in the RRD dabase header file. E.g. renames the source for the data etc.

# Parameters

`filename`  
RRD database file name.

`options`  
Options with RRD database file properties which will be changed. See rrd tune man page for details.

# Return Values
