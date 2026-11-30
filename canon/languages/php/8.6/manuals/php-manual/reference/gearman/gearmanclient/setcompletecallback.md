<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/setcompletecallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::setCompleteCallback

Set a function to be called on task completion

# Description

    bool GearmanClient::setCompleteCallback(callable $callback)

Use to set a callback function to be called when a `GearmanTask` is completed, or when GearmanJob::sendComplete is invoked by a worker (whichever happens first).

This callback executes only when executing a `GearmanTask` using GearmanClient::runTasks. It is not used for individual jobs.

# Parameters

# Return Values

# See Also

GearmanClient::setDataCallback

GearmanClient::setCreatedCallback

GearmanClient::setExceptionCallback

GearmanClient::setFailCallback

GearmanClient::setStatusCallback

GearmanClient::setWarningCallback

GearmanClient::setWorkloadCallback
