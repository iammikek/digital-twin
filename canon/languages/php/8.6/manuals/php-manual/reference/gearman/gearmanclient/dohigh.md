<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/dohigh.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::doHigh

Run a single high priority task

# Description

    string GearmanClient::doHigh(string $function, string $workload, [string $unique = null])

Runs a single high priority task and returns a string representation of the result. It is up to the `GearmanClient` and `GearmanWorker` to agree on the format of the result. High priority tasks will get precedence over normal and low priority tasks in the job queue.

# Parameters

`function`  

`workload`  

`unique`  

# Return Values

A string representing the results of running a task.

# See Also

GearmanClient::doNormal

GearmanClient::doLow

GearmanClient::doBackground

GearmanClient::doHighBackground

GearmanClient::doLowBackground
