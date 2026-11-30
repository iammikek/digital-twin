<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/dojobhandle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::doJobHandle

Get the job handle for the running task

# Description

    string GearmanClient::doJobHandle()

Gets that job handle for a running task. This should be used between repeated GearmanClient::doNormal calls. The job handle can then be used to get information on the task.

# Parameters

# Return Values

The job handle for the running task.

# See Also

GearmanClient::jobStatus
