<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/echo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::echo

Send data to all job servers to see if they echo it back \[deprecated\]

# Description

    bool GearmanClient::echo(string $workload)

The GearmanClient::echo method is deprecated as of pecl/gearman 1.0.0. Use GearmanClient::ping.

# Parameters

`workload`  
Some arbitrary serialized data to be echo back

# Return Values
