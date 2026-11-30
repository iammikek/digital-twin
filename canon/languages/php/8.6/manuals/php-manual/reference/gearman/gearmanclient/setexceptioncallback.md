<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/setexceptioncallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::setExceptionCallback

Set a callback for worker exceptions

# Description

    bool GearmanClient::setExceptionCallback(callable $callback)

Specifies a callback function to call when a worker for a task sends an exception.

# Parameters

# Return Values

# See Also

GearmanClient::setDataCallback

GearmanClient::setCompleteCallback

GearmanClient::setCreatedCallback

GearmanClient::setFailCallback

GearmanClient::setStatusCallback

GearmanClient::setWarningCallback

GearmanClient::setWorkloadCallback
