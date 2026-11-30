<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/getbufferenabled.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::getBufferEnabled

Determin if buffer enabled

# Description

    bool SeasLog::getBufferEnabled()

Result join [seaslog.use_buffer](#ini.seaslog.use-buffer) and [seaslog.buffer_disabled_in_cli](#ini.seaslog.buffer-disabled-in-cli).

# Parameters

# Return Values

Return TRUE on [seaslog.use_buffer](#ini.seaslog.use-buffer) is true. If switch [seaslog.buffer_disabled_in_cli](#ini.seaslog.buffer-disabled-in-cli) on, and running in cli, seaslog.use_buffer setting will be discarded, Seaslog write to the Data Store IMMEDIATELY.

# Examples

<div class="example">

<div class="title">

`SeasLog::getBufferEnabled` example

</div>

```
<?php

var_dump(SeasLog::getBufferEnabled());

?>

   
```

    bool(false)

       

</div>

# See Also

seaslog.use_buffer

seaslog.buffer_size

seaslog.buffer_disabled_in_cli

SeasLog::getBuffer

SeasLog::flushBuffer
