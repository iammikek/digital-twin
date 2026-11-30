<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/addtaskhighbackground.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::addTaskHighBackground

Add a high priority background task to be run in parallel

# Description

    GearmanTask GearmanClient::addTaskHighBackground(string $function_name, string $workload, [mixed $context = null], [string $unique_key = null])

Adds a high priority background task to be run in parallel with other tasks. Call this method for all the tasks to be run in parallel, then call GearmanClient::runTasks to perform the work. Tasks with a high priority will be selected from the queue before those of normal or low priority.

# Parameters

`function_name`  

`workload`  

`context`  

`unique_key`  

# Return Values

A `GearmanTask` object or `false` if the task could not be added.

# See Also

GearmanClient::addTask

GearmanClient::addTaskHigh

GearmanClient::addTaskLow

GearmanClient::addTaskBackground

GearmanClient::addTaskLowBackground

GearmanClient::runTasks
