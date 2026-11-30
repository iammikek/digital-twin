<!-- Source: PHP Documentation, php/doc-en, reference/event/eventconfig/setflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventConfig::setFlags

Sets one or more flags that configure how the eventual EventBase will be initialized

# Description

    bool EventConfig::setFlags(int $flags)

Sets one or more flags to configure what parts of the eventual EventBase will be initialized, and how they'll work.

# Parameters

`flags`  
One of `EventBase::LOOP_*` constants. See [EventBase constants](#eventbase.constants).

# Return Values

# See Also

EventBase::getFeatures
