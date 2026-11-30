<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/setcreatedcallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::setCreatedCallback

Set a callback for when a task is queued

# Description

    bool GearmanClient::setCreatedCallback(callable $callback)

Sets a callback function to be called when a task is received and queued by the Gearman job server.

# Parameters

# Return Values

# See Also

GearmanClient::setDataCallback

GearmanClient::setCompleteCallback

GearmanClient::setExceptionCallback

GearmanClient::setFailCallback

GearmanClient::setStatusCallback

GearmanClient::setWarningCallback

GearmanClient::setWorkloadCallback
