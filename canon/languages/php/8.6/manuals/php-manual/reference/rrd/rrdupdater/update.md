<!-- Source: PHP Documentation, php/doc-en, reference/rrd/rrdupdater/update.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RRDUpdater::update

Update the RRD database file

# Description

    bool RRDUpdater::update(array $values, [string $time = time()])

Updates the RRD file defined via RRDUpdater::\_\_construct. The file is updated with a specific values.

# Parameters

`values`  
Data for update. Key is data source name.

`time`  
Time value for updating the RRD with a particular data. Default value is current time.

# Return Values

# Errors/Exceptions

Throws a `Exception` on error.

# Examples

<div class="example">

<div class="title">

RRDUpdater::update examples

</div>

```
<?php
$updator = new RRDUpdater("speed.rrd");
//updates the data source "speed" with value "12411"
//for time defined by timestamp "920807700"
$updator->update(array("speed" => "12411"), "920807700");
?>

   
```

</div>
