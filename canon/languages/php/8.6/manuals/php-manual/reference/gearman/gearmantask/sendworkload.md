<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmantask/sendworkload.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanTask::sendWorkload

Send data for a task

# Description

    int GearmanTask::sendWorkload(string $data)

# Parameters

`data`  
Data to send to the worker.

# Return Values

The length of data sent, or `false` if the send failed.

# See Also

GearmanTask::recvData
