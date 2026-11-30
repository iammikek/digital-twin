<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanworker/unregister.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanWorker::unregister

Unregister a function name with the job servers

# Description

    bool GearmanWorker::unregister(string $function_name)

Unregisters a function name with the job servers ensuring that no more jobs (for that function) are sent to this worker.

# Parameters

`function_name`  
The name of a function to register with the job server

# Return Values

A standard Gearman return value.

# See Also

GearmanWorker::register

GearmanWorker::unregisterAll
