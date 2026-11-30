<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmantask/unique.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanTask::unique

Get the unique identifier for a task

# Description

    false GearmanTask::unique()

Returns the unique identifier for this task. This is assigned by the `GearmanClient`, as opposed to the job handle which is set by the Gearman job server.

# Parameters

# Return Values

The unique identifier, or `false` if no identifier is assigned.

# See Also

GearmanClient::do

GearmanClient::addTask
