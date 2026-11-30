<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanjob/sendstatus.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanJob::sendStatus

Send status

# Description

    bool GearmanJob::sendStatus(int $numerator, int $denominator)

Sends status information to the job server and any listening clients. Use this to specify what percentage of the job has been completed.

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
