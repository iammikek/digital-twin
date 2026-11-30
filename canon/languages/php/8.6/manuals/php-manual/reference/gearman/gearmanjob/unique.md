<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanjob/unique.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanJob::unique

Get the unique identifier

# Description

    false GearmanJob::unique()

Returns the unique identifier for this job. The identifier is assigned by the client.

# Parameters

# Return Values

An opaque unique identifier, or `false` if the job has not yet been initialized.

# See Also

GearmanClient::do

GearmanTask::uuid
