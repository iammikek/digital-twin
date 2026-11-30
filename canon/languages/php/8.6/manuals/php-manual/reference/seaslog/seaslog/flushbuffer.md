<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/flushbuffer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::flushBuffer

Flush logs buffer, dump to appender file, or send to remote api with tcp/udp

# Description

    bool SeasLog::flushBuffer()

Flush logs buffer by [seaslog.appender](#ini.seaslog.appender): dump to file, or send to remote api with tcp/udp.

> [!NOTE]
> See also: [seaslog.appender_retry](#ini.seaslog.appender-retry) [seaslog.remote_host](#ini.seaslog.remote-host) [seaslog.remote_port](#ini.seaslog.remote-port)

# Parameters

# Return Values

Return TRUE on flush buffer success, FALSE on failure.

# Examples

<div class="example">

<div class="title">

`SeasLog::flushBuffer` example

</div>

```
<?php

SeasLog::info('info log');
SeasLog::debug('debug log');
var_dump(SeasLog::getBuffer());
var_dump(SeasLog::flushBuffer());
var_dump(SeasLog::getBuffer());

?>

   
```

    array(1) {
      ["/var/log/www/default/20180707.log"]=>
      array(2) {
        [0]=>
        string(79) "2018-07-07 10:47:58 | INFO | 71910 | 5b4029ded6009 | 1530931678.877 | info log
    "
        [1]=>
        string(81) "2018-07-07 10:47:58 | DEBUG | 71910 | 5b4029ded6009 | 1530931678.877 | debug log
    "
      }
    }
    bool(true)
    array(0) {
    }

       

</div>

# See Also

seaslog.use_buffer

seaslog.buffer_size

seaslog.buffer_disabled_in_cli

SeasLog::getBufferEnabled

SeasLog::getBuffer
