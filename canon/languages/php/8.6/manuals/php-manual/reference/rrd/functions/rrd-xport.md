<!-- Source: PHP Documentation, php/doc-en, reference/rrd/functions/rrd-xport.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rrd_xport

Exports the information about RRD database

# Description

    array rrd_xport(array $options)

Exports the information about RRD database file. This data can be converted to XML file via user space PHP script and then restored back as RRD database file.

# Parameters

`options`  
Array of options for the export, see rrd xport man page.

# Return Values

Array with information about RRD database file,.
