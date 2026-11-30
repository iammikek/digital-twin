<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/addtasklowbackground.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::addTaskLowBackground

Add a low priority background task to be run in parallel

# Description

    GearmanTask GearmanClient::addTaskLowBackground(string $function_name, string $workload, [mixed $context = null], [string $unique_key = null])

Adds a low priority background task to be run in parallel with other tasks. Call this method for all the tasks to be run in parallel, then call GearmanClient::runTasks to perform the work. Tasks with a low priority will be selected from the queue after those of normal or high priority.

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

GearmanClient::addTaskHighBackground

GearmanClient::runTasks
