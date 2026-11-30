<!-- Source: PHP Documentation, php/doc-en, reference/rrd/rrdcreator/addarchive.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RRDCreator::addArchive

Adds RRA - archive of data values for each data source

# Description

    void RRDCreator::addArchive(string $description)

Adds RRA definition by description of archive. Archive consists of a number of data values or statistics for each of the defined data-sources (DS). Data sources are defined by method RRDCreator::addDataSource. You need call this method for each requested archive.

# Parameters

`description`  
Definition of archive - RRA. This has same format as RRA definition in rrd create command. See man page of rrd create for more details.

# Return Values
