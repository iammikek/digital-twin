<!-- Source: PHP Documentation, php/doc-en, reference/rrd/functions/rrd-lastupdate.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rrd_lastupdate

Gets information about last updated data

# Description

    array rrd_lastupdate(string $filename)

Gets array of the UNIX timestamp and the values stored for each date in the most recent update of the RRD database file.

# Parameters

`file`  
RRD database file name.

# Return Values

Array of information about last update,.
