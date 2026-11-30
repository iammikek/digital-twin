<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanjob/senddata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanJob::sendData

Send data for a running job

# Description

    bool GearmanJob::sendData(string $data)

Sends data to the job server (and any listening clients) for this job.

# Parameters

`data`  
Arbitrary serialized data.

# Return Values

# See Also

GearmanJob::workload

GearmanTask::data
