<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/closeloggerstream.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::closeLoggerStream

Manually release stream flow from logger

# Description

    bool SeasLog::closeLoggerStream(int $model, string $logger)

Manually release stream flow from logger. SeasLog caches the stream handle opened by the log logger to save the overhead of creating a stream. The handle will be automatically released at the end of the request. If in CLI mode, the process will also automatically release when it exits. Or you can use the following functions to manually release(manually release function needs to update SeasLog 1.8.6 or updated version).

# Parameters

`model`  
Constant int. [SEASLOG_CLOSE_LOGGER_STREAM_MOD_ALL](#constant.seaslog-close-logger-stream-mod-all), [SEASLOG_CLOSE_LOGGER_STREAM_MOD_ASSIGN](#constant.seaslog-close-logger-stream-mod-assign)

`logger`  
The logger name.

# Return Values

Return TRUE on released stream flow success, FALSE on failure.

# Examples

<div class="example">

<div class="title">

SeasLog::closeLoggerStream example

</div>

```
<?php

var_dump(SeasLog::closeLoggerStream());
var_dump(SeasLog::closeLoggerStream(SEASLOG_CLOSE_LOGGER_STREAM_MOD_ALL));
var_dump(SeasLog::closeLoggerStream(SEASLOG_CLOSE_LOGGER_STREAM_MOD_ASSIGN, 'logger_name'));

?>

   
```

    bool(true)
    bool(true)
    bool(true)


       

</div>

# See Also

SeasLog::setLogger

SeasLog::getLastLogger
