<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanjob/data.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanJob::data

Send data for a running job (deprecated)

# Description

    bool GearmanJob::data(string $data)

Sends data to the job server (and any listening clients) for this job.

> [!NOTE]
> This method has been replaced by GearmanJob::sendData in the 0.6.0 release of the Gearman extension.

# Parameters

`data`  
Arbitrary serialized data.

# Return Values

# See Also

GearmanJob::workload

GearmanTask::data
