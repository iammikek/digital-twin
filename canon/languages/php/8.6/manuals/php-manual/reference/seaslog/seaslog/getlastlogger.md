<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/getlastlogger.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::getLastLogger

Get SeasLog last logger path

# Description

    string SeasLog::getLastLogger()

Use the Function SeasLog::getLastLogger will get the value of [seaslog.default_logger](#ini.seaslog.default-logger) what configured in php.ini(seaslog.ini).

# Parameters

# Return Values

Use the Function SeasLog::setLogger will change the value of function SeasLog::getLastLogger.

# Examples

<div class="example">

<div class="title">

`SeasLog::getLastLogger` example

</div>

```
<?php

var_dump(SeasLog::getLastLogger());
SeasLog::setLogger('theNewLogger');
var_dump(SeasLog::getLastLogger());
?>

   
```

    string(7) "default"
    string(12) "theNewLogger"

       

</div>

# See Also

SeasLog::setLogger
