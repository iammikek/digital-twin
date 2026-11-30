<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/getbuffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::getBuffer

Get the logs buffer in memory as array

# Description

    array SeasLog::getBuffer()

# Parameters

# Return Values

Return an array from logs buffer in memory.

# Examples

<div class="example">

<div class="title">

`SeasLog::getBuffer` example

</div>

```
<?php

var_dump(SeasLog::info('info log'));
var_dump(SeasLog::debug('debug log'));
var_dump(SeasLog::getBuffer());

?>

   
```

    bool(true)
    bool(true)
    array(1) {
      ["/var/log/www/default/20180707.log"]=>
      array(2) {
        [0]=>
        string(79) "2018-07-07 10:43:32 | INFO | 71785 | 5b4028d4c58d5 | 1530931412.810 | info log
    "
        [1]=>
        string(81) "2018-07-07 10:43:32 | DEBUG | 71785 | 5b4028d4c58d5 | 1530931412.810 | debug log
    "
      }
    }

       

</div>

# See Also

seaslog.use_buffer

seaslog.buffer_size

seaslog.buffer_disabled_in_cli

SeasLog::getBufferEnabled

SeasLog::flushBuffer
