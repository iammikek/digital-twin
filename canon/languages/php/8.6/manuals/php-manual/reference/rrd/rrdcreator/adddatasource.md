<!-- Source: PHP Documentation, php/doc-en, reference/rrd/rrdcreator/adddatasource.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RRDCreator::addDataSource

Adds data source definition for RRD database

# Description

    void RRDCreator::addDataSource(string $description)

RRD can accept input from several data sources (DS), e.g incoming and outgoing traffic. This method adds data source by description. You need call this method for each data source.

# Parameters

`description`  
Definition of data source - DS. This has same format as DS definition in rrd create command. See man page of rrd create for more details.

# Return Values
