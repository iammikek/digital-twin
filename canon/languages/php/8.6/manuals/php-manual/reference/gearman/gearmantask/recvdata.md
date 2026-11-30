<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmantask/recvdata.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanTask::recvData

Read work or result data into a buffer for a task

# Description

    false GearmanTask::recvData(int $data_len)

# Parameters

`data_len`  
Length of data to be read.

# Return Values

An array whose first element is the length of data read and the second is the data buffer. Returns `false` if the read failed.

# See Also

GearmanTask::sendData
