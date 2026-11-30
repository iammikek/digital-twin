<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/ping.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::ping

Send data to all job servers to see if they echo it back

# Description

    bool GearmanClient::ping(string $workload)

Sends some arbitrary data to all job servers to see if they echo it back. The data sent is not used or processed in any other way. Primarily used for testing and debugging.

# Parameters

`workload`  
Some arbitrary serialized data to be echo back

# Return Values
