<!-- Source: PHP Documentation, php/doc-en, reference/event/eventdnsbase/countnameservers.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventDnsBase::countNameservers

Gets the number of configured nameservers

# Description

    int EventDnsBase::countNameservers()

Gets the number of configured nameservers

# Parameters

# Return Values

Returns the number of configured nameservers(not necessarily the number of running nameservers). This is useful for double-checking whether our calls to the various nameserver configuration functions have been successful.
