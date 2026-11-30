<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmantask/uuid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanTask::uuid

Get the unique identifier for a task (deprecated)

# Description

    string GearmanTask::uuid()

Returns the unique identifier for this task. This is assigned by the `GearmanClient`, as opposed to the job handle which is set by the Gearman job server.

> [!NOTE]
> This method has been replaced by GearmanTask::unique in the 0.6.0 release of the Gearman extension.

# Parameters

# Return Values

The unique identifier, or `false` if no identifier is assigned.

# See Also

GearmanClient::do

GearmanClient::addTask
