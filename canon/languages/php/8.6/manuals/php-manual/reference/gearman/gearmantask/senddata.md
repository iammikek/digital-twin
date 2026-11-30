<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmantask/senddata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanTask::sendData

Send data for a task (deprecated)

# Description

    int GearmanTask::sendData(string $data)

# Parameters

`data`  
Data to send to the worker.

# Return Values

The length of data sent, or `false` if the send failed.

# See Also

GearmanTask::recvData
