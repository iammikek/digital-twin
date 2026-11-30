<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/setworkloadcallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::setWorkloadCallback

Set a callback for accepting incremental data updates

# Description

    bool GearmanClient::setWorkloadCallback(callable $callback)

Sets a callback function to be called when a worker needs to send back data prior to job completion. A worker can do this when it needs to send updates, send partial results, or flush data during long running jobs.

# Parameters

# Return Values

# See Also

GearmanClient::setDataCallback

GearmanClient::setCompleteCallback

GearmanClient::setCreatedCallback

GearmanClient::setExceptionCallback

GearmanClient::setFailCallback

GearmanClient::setStatusCallback

GearmanClient::setWarningCallback
