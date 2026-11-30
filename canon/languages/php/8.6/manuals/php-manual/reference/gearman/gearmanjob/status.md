<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanjob/status.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanJob::status

Send status (deprecated)

# Description

    bool GearmanJob::status(int $numerator, int $denominator)

Sends status information to the job server and any listening clients. Use this to specify what percentage of the job has been completed.

> [!NOTE]
> This method has been replaced by GearmanJob::sendStatus in the 0.6.0 release of the Gearman extension.

# Parameters

`numerator`  
The numerator of the percentage completed expressed as a fraction.

`denominator`  
The denominator of the percentage completed expressed as a fraction.

# Return Values

# See Also

GearmanClient::jobStatus

GearmanTask::taskDenominator

GearmanTask::taskNumerator
