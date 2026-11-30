<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/dolowbackground.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::doLowBackground

Run a low priority task in the background

# Description

    string GearmanClient::doLowBackground(string $function, string $workload, [string $unique = null])

Runs a low priority task in the background, returning a job handle which can be used to get the status of the running task. Normal and high priority tasks take precedence over low priority tasks in the job queue.

# Parameters

`function`  

`workload`  

`unique`  

# Return Values

The job handle for the submitted task.

# See Also

GearmanClient::doNormal

GearmanClient::doHigh

GearmanClient::doLow

GearmanClient::doBackground

GearmanClient::doHighBackground
