<!-- Source: PHP Documentation, php/doc-en, reference/rrd/functions/rrd-last.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rrd_last

Gets unix timestamp of the last sample

# Description

    int rrd_last(string $filename)

Returns the UNIX timestamp of the most recent update of the RRD database.

# Parameters

`filename`  
RRD database file name.

# Return Values

Integer as unix timestamp of the most recent data from the RRD database.
