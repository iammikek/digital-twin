<!-- Source: PHP Documentation, php/doc-en, reference/event/eventdnsbase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents Libevent's DNS base structure. Used to resolve DNS asynchronously, parse configuration files like resolv.conf etc.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EventDnsBase

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

EventDnsBase

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventDnsBase::OPTION_SEARCH

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventDnsBase::OPTION_NAMESERVERS

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventDnsBase::OPTION_MISC

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventDnsBase::OPTION_HOSTSFILE

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventDnsBase::OPTIONS_ALL

</div>

<div data-wrapper="1" role="class">

15

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventDnsBase::DISABLE_WHEN_INACTIVE

</div>

<div data-wrapper="1" role="class">

32768

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventDnsBase::INITIALIZE_NAMESERVERS

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventDnsBase::NAMESERVERS_NO_DEFAULT

</div>

<div data-wrapper="1" role="class">

65536

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`EventDnsBase::OPTION_SEARCH`  
Tells to read the domain and search fields from the `resolv.conf` file and the `ndots` option, and use them to decide which domains(if any) to search for hostnames that aren’t fully-qualified.

`EventDnsBase::OPTION_NAMESERVERS`  
Tells to learn the nameservers from the `resolv.conf` file.

`EventDnsBase::OPTION_MISC`  

`EventDnsBase::OPTION_HOSTSFILE`  
Tells to read a list of hosts from `/etc/hosts` as part of loading the `resolv.conf` file.

`EventDnsBase::OPTIONS_ALL`  
Tells to learn as much as it can from the `resolv.conf` file.

`EventDnsBase::DISABLE_WHEN_INACTIVE`  
Do not prevent the libevent event loop from exiting when we have no active DNS requests.

`EventDnsBase::INITIALIZE_NAMESERVERS`  
Process the `resolv.conf`.

`EventDnsBase::NAMESERVERS_NO_DEFAULT`  
Do not add default nameserver if there are no nameservers in the `resolv.conf`.

</div>
