<!-- Source: PHP Documentation, php/doc-en, reference/event/eventconfig/avoidmethod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventConfig::avoidMethod

Tells libevent to avoid specific event method

# Description

    bool EventConfig::avoidMethod(string $method)

Tells libevent to avoid specific event method(backend). See [Creating an event base](http://www.wangafu.net/~nickm/libevent-book/Ref2_eventbase.html#_creating_an_event_base).

# Parameters

`method`  
The backend method to avoid. See [EventConfig constants](#eventconfig.constants).

# Return Values

# Examples

<div class="example">

<div class="title">

`EventConfig::avoidMethod` example

</div>

```
<?php
$cfg = new EventConfig();
if ($cfg->avoidMethod("select")) {
    echo "'select' method avoided\n";
}
?>

   
```

</div>

# See Also

EventBase::\_\_construct
