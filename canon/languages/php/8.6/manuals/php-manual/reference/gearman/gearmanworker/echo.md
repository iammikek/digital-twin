<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanworker/echo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanWorker::echo

Test job server response

# Description

    bool GearmanWorker::echo(string $workload)

Sends data to all job servers to see if they echo it back. This is a test function to see if job servers are responding properly.

# Parameters

`workload`  
Arbitrary serialized data

# Return Values

Standard Gearman return value.

# See Also

GearmanClient::echo
