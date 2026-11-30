<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanworker/unregisterall.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanWorker::unregisterAll

Unregister all function names with the job servers

# Description

    bool GearmanWorker::unregisterAll()

Unregisters all previously registered functions, ensuring that no more jobs are sent to this worker.

# Parameters

# Return Values

A standard Gearman return value.

# See Also

GearmanWorker::register

GearmanWorker::unregister
