<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/addtask.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::addTask

Add a task to be run in parallel

# Description

    GearmanTask GearmanClient::addTask(string $function_name, string $workload, [mixed $context = null], [string $unique_key = null])

Adds a task to be run in parallel with other tasks. Call this method for all the tasks to be run in parallel, then call GearmanClient::runTasks to perform the work. Note that enough workers need to be available for the tasks to all run in parallel.

# Parameters

`function_name`  

`workload`  

`context`  

`unique_key`  

# Return Values

A `GearmanTask` object or `false` if the task could not be added.

# Examples

<div class="example">

<div class="title">

Basic submission of two tasks

</div>

```
<?php

# Create our gearman client
$gmclient= new GearmanClient();

# add the default job server
$gmclient->addServer();

# set a function to be called when the work is complete
$gmclient->setCompleteCallback("complete");

# add a task to perform the "reverse" function on the string "Hello World!"
$gmclient->addTask("reverse", "Hello World!", null, "1");

# add another task to perform the "reverse" function on the string "!dlroW olleH"
$gmclient->addTask("reverse", "!dlroW olleH", null, "2");

# run the tasks
$gmclient->runTasks();

function complete($task)
{
  print "COMPLETE: " . $task->unique() . ", " . $task->data() . "\n";
}

?>

    
```

    COMPLETE: 2, Hello World!
    COMPLETE: 1, !dlroW olleH

        

</div>

<div class="example">

<div class="title">

Basic submission of two tasks with passing application context

</div>

```
<?php

$client = new GearmanClient();
$client->addServer();

# set a function to be called when the work is complete
$client->setCompleteCallback("reverse_complete");

# Add some tasks for a placeholder of where to put the results
$results = array();
$client->addTask("reverse", "Hello World!", $results, "t1");
$client->addTask("reverse", "!dlroW olleH", $results, "t2");

$client->runTasks();

# The results should now be filled in from the callbacks
foreach ($results as $id => $result)
   echo $id . ": " . $result['handle'] . ", " . $result['data'] . "\n";


function reverse_complete($task, $results)
{
   $results[$task->unique()] = array("handle"=>$task->jobHandle(), "data"=>$task->data());
}

?>

    
```

    t2: H.foo:21, Hello World!
    t1: H:foo:22, !dlroW olleH

        

</div>

# See Also

GearmanClient::addTaskHigh

GearmanClient::addTaskLow

GearmanClient::addTaskBackground

GearmanClient::addTaskHighBackground

GearmanClient::addTaskLowBackground

GearmanClient::runTasks
