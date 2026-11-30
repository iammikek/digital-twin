<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/setclientcallback.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::setClientCallback

Callback function when there is a data packet for a task (deprecated)

# Description

    void GearmanClient::setClientCallback(callable $callback)

Sets the callback function for accepting data packets for a task.

> [!NOTE]
> This method has been replaced by GearmanClient::setDataCallback in the 0.6.0 release of the Gearman extension.

# Parameters

# Return Values

# See Also

GearmanClient::setCompleteCallback

GearmanClient::setCreatedCallback

GearmanClient::setDataCallback

GearmanClient::setExceptionCallback

GearmanClient::setFailCallback

GearmanClient::setStatusCallback

GearmanClient::setWarningCallback

GearmanClient::setWorkloadCallback
