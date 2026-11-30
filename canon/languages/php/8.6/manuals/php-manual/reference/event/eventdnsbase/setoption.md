<!-- Source: PHP Documentation, php/doc-en, reference/event/eventdnsbase/setoption.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventDnsBase::setOption

Set the value of a configuration option

# Description

    bool EventDnsBase::setOption(string $option, string $value)

Set the value of a configuration option.

# Parameters

`option`  
The currently available configuration options are: `"ndots"`, `"timeout"`, `"max-timeouts"`, `"max-inflight"`, and `"attempts"`.

`value`  
Option value.

# Return Values
