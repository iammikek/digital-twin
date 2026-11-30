<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/setlogger.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::setLogger

Set SeasLog logger name

# Description

    bool SeasLog::setLogger(string $logger)

Use the Function SeasLog::setLogger will change the value of function SeasLog::getLastLogger. Than's mean, SeasLog will record loginfo into the logger directory.

# Parameters

`logger`  
Logger name.

# Return Values

Return TRUE on created logger disectory success, FALSE on failure.

# Examples

<div class="example">

<div class="title">

`SeasLog::setLogger` example

</div>

```
<?php

var_dump(SeasLog::setLogger('testModule/testLogger'));

?>

   
```

    bool(true)

       

</div>

# See Also

SeasLog::getLastLogger

SeasLog::closeLoggerStream
