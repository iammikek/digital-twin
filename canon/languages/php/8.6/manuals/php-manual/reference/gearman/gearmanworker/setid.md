<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanworker/setid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanWorker::setId

Give the worker an identifier so it can be tracked when asking gearmand for the list of available workers

# Description

    bool GearmanWorker::setId(string $id)

Assigns the worker an identifier.

# Parameters

`id`  
A string identifier.

# Return Values

# Examples

<div class="example">

<div class="title">

`GearmanWorker::setId` example

</div>

Set an identifier for a simple worker.

```
<?php
$worker= new GearmanWorker();
$worker->setId('test');
?>

   
```

    Run the following command:
    gearadmin --workers

    Output:
    30 ::3a3a:3361:3361:3a33%976303667 - : test

       

</div>
