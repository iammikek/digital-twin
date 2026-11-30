<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanjob/fail.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanJob::fail

Send fail status (deprecated)

# Description

    bool GearmanJob::fail()

Sends failure status for this job, indicating that the job failed in a known way (as opposed to failing due to a thrown exception).

> [!NOTE]
> This method has been replaced by GearmanJob::sendFail in the 0.6.0 release of the Gearman extension.

# Parameters

# Return Values

# See Also

GearmanJob::sendException

GearmanJob::setReturn

GearmanJob::sendStatus

GearmanJob::sendWarning
