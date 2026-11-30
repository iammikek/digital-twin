<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/sapi-windows-set-ctrl-handler.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sapi_windows_set_ctrl_handler

Set or remove a CTRL event handler

# Description

    bool sapi_windows_set_ctrl_handler(callable $handler, [bool $add = true])

Sets or removes a `CTRL` event handler, which allows Windows CLI processes to intercept or ignore `CTRL+C` and `CTRL+BREAK` events. Note that in multithreaded environments, this is only possible when called from the main thread.

# Parameters

`handler`  
A callback function to set or remove. If set, this function will be called whenever a <span class="keycombo"> +CTRL+ +C+ </span> or <span class="keycombo"> +CTRL+ +BREAK+ </span> event occurs. The function is supposed to have the following signature:

    void handler(int $event)

`event`  
The CTRL event which has been received; either `PHP_WINDOWS_EVENT_CTRL_C` or `PHP_WINDOWS_EVENT_CTRL_BREAK`.

Setting a `null` `handler` causes the process to ignore <span class="keycombo"> +CTRL+ +C+ </span> events, but not <span class="keycombo"> +CTRL+ +BREAK+ </span> events.

`add`  
If `true`, the handler is set. If `false`, the handler is removed.

# Return Values

# Examples

<div id="sapi-windows-set-ctrl-handler.example.basic" class="example">

<div class="title">

Basic `sapi_windows_set_ctrl_handler` Usage

</div>

This example shows how to intercept `CTRL` events.

```
<?php
function ctrl_handler(int $event)
{
    switch ($event) {
        case PHP_WINDOWS_EVENT_CTRL_C:
            echo "You have pressed CTRL+C\n";
            break;
        case PHP_WINDOWS_EVENT_CTRL_BREAK:
            echo "You have pressed CTRL+BREAK\n";
            break;
    }
}

sapi_windows_set_ctrl_handler('ctrl_handler');
while (true); // infinite loop, so the handler can be triggered
?>

   
```

</div>

# See Also

sapi_windows_generate_ctrl_event
