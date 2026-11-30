<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/dolow.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::doLow

Run a single low priority task

# Description

    string GearmanClient::doLow(string $function, string $workload, [string $unique = null])

Runs a single low priority task and returns a string representation of the result. It is up to the `GearmanClient` and `GearmanWorker` to agree on the format of the result. Normal and high priority tasks will get precedence over low priority tasks in the job queue.

# Parameters

`function`  

`workload`  

`unique`  

# Return Values

A string representing the results of running a task.

# See Also

GearmanClient::doNormal

GearmanClient::doHigh

GearmanClient::doBackground

GearmanClient::doHighBackground

GearmanClient::doLowBackground
