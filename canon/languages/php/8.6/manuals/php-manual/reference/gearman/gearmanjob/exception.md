<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanjob/exception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanJob::exception

Send exception for running job (deprecated)

# Description

    bool GearmanJob::exception(string $exception)

Sends the supplied exception when this job is running.

> [!NOTE]
> This method has been replaced by GearmanJob::sendException in the 0.6.0 release of the Gearman extension.

# Parameters

`exception`  
An exception description.

# Return Values

# See Also

GearmanJob::setReturn

GearmanJob::sendStatus

GearmanJob::sendWarning
