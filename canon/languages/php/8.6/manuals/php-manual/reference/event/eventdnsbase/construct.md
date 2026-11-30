<!-- Source: PHP Documentation, php/doc-en, reference/event/eventdnsbase/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventDnsBase::\_\_construct

Constructs EventDnsBase object

# Description

<div data-wrapper="1" role="EventDnsBase">

public

</div>

<div data-wrapper="1" role="EventDnsBase">

EventDnsBase::\_\_construct

</div>

<div data-wrapper="1" role="EventDnsBase">

EventBase

</div>

<div data-wrapper="1" role="EventDnsBase">

base

</div>

<div data-wrapper="1" role="EventDnsBase">

int

</div>

<div data-wrapper="1" role="EventDnsBase">

bool

</div>

<div data-wrapper="1" role="EventDnsBase">

initialize

</div>

Constructs EventDnsBase object.

# Parameters

`base`  
Event base.

`initialize`  
If `initialize` is `true`, it attempts to use the underlying operating system defaults to configure the DNS base sensibly. If it is `false`, the DNS base is left unconfigured, with no nameservers or options set. In the latter case the DNS base should be configured manually, e.g. with EventDnsBase::parseResolvConf.

If `initialize` is an integer, it must be one of the following flags:

| Flag | Description |
|----|----|
| `EventDnsBase::DISABLE_WHEN_INACTIVE` | Do not prevent the libevent event loop from exiting when we have no active DNS requests. |
| `EventDnsBase::INITIALIZE_NAMESERVERS` | Process the `resolv.conf`. |
| `EventDnsBase::NAMESERVERS_NO_DEFAULT` | Do not add default nameserver if there are no nameservers in the `resolv.conf`. |

# Errors/Exceptions

If `initialize` has a type other than `intbool`, a TypeError is thrown.

If the value of `initialize` is invalid, a EventException is thrown.

# Changelog

| Version | Description |
|----|----|
| PECL event 3.1.3 | If `initialize` has a type other than `intbool`, a TypeError is thrown. |
| PECL event 3.1.0RC1 | The type of the `initialize` parameter has been changed from `bool` to `mixed`. The value can be either `bool` (preserving the previous meaning) or one of the following constants: `EventDnsBase::DISABLE_WHEN_INACTIVE`, `EventDnsBase::INITIALIZE_NAMESERVERS`, or `EventDnsBase::NAMESERVERS_NO_DEFAULT`. |
