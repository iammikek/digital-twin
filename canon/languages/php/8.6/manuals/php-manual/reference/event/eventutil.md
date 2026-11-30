<!-- Source: PHP Documentation, php/doc-en, reference/event/eventutil.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`EventUtil` is a singleton with supplementary methods and constants.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EventUtil

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

EventUtil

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

EventUtil::AF_INET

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

EventUtil::AF_INET6

</div>

<div data-wrapper="1" role="class">

10

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::AF_UNSPEC

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::LIBEVENT_VERSION_NUMBER

</div>

<div data-wrapper="1" role="class">

33559808

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_DEBUG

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

EventUtil::SO_REUSEADDR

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

EventUtil::SO_KEEPALIVE

</div>

<div data-wrapper="1" role="class">

9

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_DONTROUTE

</div>

<div data-wrapper="1" role="class">

5

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_LINGER

</div>

<div data-wrapper="1" role="class">

13

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_BROADCAST

</div>

<div data-wrapper="1" role="class">

6

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_OOBINLINE

</div>

<div data-wrapper="1" role="class">

10

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_SNDBUF

</div>

<div data-wrapper="1" role="class">

7

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_RCVBUF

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

EventUtil::SO_SNDLOWAT

</div>

<div data-wrapper="1" role="class">

19

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_RCVLOWAT

</div>

<div data-wrapper="1" role="class">

18

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_SNDTIMEO

</div>

<div data-wrapper="1" role="class">

21

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_RCVTIMEO

</div>

<div data-wrapper="1" role="class">

20

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_TYPE

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SO_ERROR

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

EventUtil::SOL_SOCKET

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

EventUtil::SOL_TCP

</div>

<div data-wrapper="1" role="class">

6

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::SOL_UDP

</div>

<div data-wrapper="1" role="class">

17

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::IPPROTO_IP

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventUtil::IPPROTO_IPV6

</div>

<div data-wrapper="1" role="class">

41

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`EventUtil::AF_INET`  
IPv4 address family

`EventUtil::AF_INET6`  
IPv6 address family

`EventUtil::AF_UNSPEC`  
Unspecified IP address family

`EventUtil::SO_DEBUG`  
Socket option. Enable socket debugging. Only allowed for processes with the `CAP_NET_ADMIN` capability or an effective user ID of `0`. (Added in event-1.6.0.)

`EventUtil::SO_REUSEADDR`  
Socket option. Indicates that the rules used in validating addresses supplied in a `bind(2)` call should allow reuse of local addresses. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_KEEPALIVE`  
Socket option. Enable sending of keep-alive messages on connection-oriented sockets. Expects an integer boolean flag. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_DONTROUTE`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_LINGER`  
Socket option. When enabled, a `close(2)` or `shutdown(2)` will not return until all queued messages for the socket have been successfully sent or the linger timeout has been reached. Otherwise, the call returns immediately and the closing is done in the background. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_BROADCAST`  
Socket option. Reports whether transmission of broadcast messages is supported. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_OOBINLINE`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_SNDBUF`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_RCVBUF`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_SNDLOWAT`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_RCVLOWAT`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_SNDTIMEO`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_RCVTIMEO`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_TYPE`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SO_ERROR`  
Socket option. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SOL_SOCKET`  
Socket option level. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SOL_TCP`  
Socket option level. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::SOL_UDP`  
Socket option level. See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::IPPROTO_IP`  
See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::IPPROTO_IPV6`  
See the `socket(7)` manual page. (Added in event-1.6.0.)

`EventUtil::LIBEVENT_VERSION_NUMBER`  
Libevent' version number at the time when Event extension had been compiled with the library.

</div>
