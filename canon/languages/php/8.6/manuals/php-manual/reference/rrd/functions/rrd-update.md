<!-- Source: PHP Documentation, php/doc-en, reference/rrd/functions/rrd-update.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rrd_update

Updates the RRD database

# Description

    bool rrd_update(string $filename, array $options)

Updates the RRD database file. The input data is time interpolated according to the properties of the RRD database file.

# Parameters

`filename`  
RRD database file name. This database will be updated.

`options`  
Options for updating the RRD database. This is list of strings. See man page of rrd update for whole list of options.

# Return Values
