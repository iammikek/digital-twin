<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanworker/register.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanWorker::register

Register a function with the job server

# Description

    bool GearmanWorker::register(string $function_name, [int $timeout = 0])

Registers a function name with the job server with an optional timeout. The timeout specifies how many seconds the server will wait before marking a job as failed. If the timeout is set to zero, there is no timeout.

# Parameters

`function_name`  
The name of a function to register with the job server

`timeout`  
An interval of time in seconds

# Return Values

A standard Gearman return value.

# See Also

GearmanWorker::unregister

GearmanWorker::unregisterAll
