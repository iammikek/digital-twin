<!-- Source: PHP Documentation, php/doc-en, reference/ev/ev/embeddablebackends.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Ev::embeddableBackends

Returns the set of backends that are embeddable in other event loops

# Description

    int Ev::embeddableBackends()

Returns the set of backends that are embeddable in other event loops.

# Parameters

# Return Values

Returns a bit mask which can containing [backend flags](#ev.constants.watcher-backends) combined using bitwise *OR* operator.

# Examples

<div class="example">

<div class="title">

Embedding loop created with kqueue backend into the default loop

</div>

```
<?php
/*
* Check if kqueue is available but not recommended and create a kqueue backend
* for use with sockets (which usually work with any kqueue implementation).
* Store the kqueue/socket-only event loop in loop_socket. (One might optionally
* use EVFLAG_NOENV, too)
*
* Example borrowed from
* http://pod.tst.eu/http://cvs.schmorp.de/libev/ev.pod#Examples_CONTENT-9
*/
$loop        = EvLoop::defaultLoop();
$socket_loop = NULL;
$embed       = NULL;

if (Ev::supportedBackends() & ~Ev::recommendedBackends() & Ev::BACKEND_KQUEUE) {
 if (($socket_loop = new EvLoop(Ev::BACKEND_KQUEUE))) {
  $embed = new EvEmbed($loop);
 }
}

if (!$socket_loop) {
 $socket_loop = $loop;
}

// Now use $socket_loop for all sockets, and $loop for anything else
?>

   
```

</div>

# See Also

EvEmbed

Ev::recommendedBackends

Ev::supportedBackends

Backend flags

Examples
