<!-- Source: PHP Documentation, php/doc-en, reference/rrd/rrdcreator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RRDCreator::\_\_construct

Creates new

RRDCreator

instance

# Description

public

RRDCreator::\_\_construct

string

path

string

startTime

int

step

0

Creates new `RRDCreator` instance.

# Parameters

`path`  
Path for newly created RRD database file.

`startTime`  
Time for the first value in RRD database. Parameter supports all formats which are supported by rrd create call.

int`step`  
Base interval in seconds with which data will be fed into the RRD database.
