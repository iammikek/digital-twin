<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanjob/complete.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanJob::complete

Send the result and complete status (deprecated)

# Description

    bool GearmanJob::complete(string $result)

Sends result data and the complete status update for this job.

> [!NOTE]
> This method has been replaced by GearmanJob::sendComplete in the 0.6.0 release of the Gearman extension.

# Parameters

`result`  
Serialized result data.

# Return Values

# See Also

GearmanJob::sendFail

GearmanJob::setReturn
