<!-- Source: PHP Documentation, php/doc-en, reference/ev/evchild.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`EvChild` watchers trigger when the process receives a `SIGCHLD` in response to some child status changes (most typically when a child dies or exits). It is permissible to install an `EvChild` watcher after the child has been forked(which implies it might have already exited), as long as the event loop isn't entered(or is continued from a watcher), i.e. forking and then immediately registering a watcher for the child is fine, but forking and registering a watcher a few event loop iterations later or in the next callback invocation is not.

</div>

<div data-wrapper="1" role="class">

It is allowed to register `EvChild` watchers in the *default loop* only.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EvChild

</div>

<div data-wrapper="1" role="class">

EvChild

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

EvWatcher

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

pid

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

rpid

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

rstatus

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`pid`  
*Readonly*. The process ID this watcher watches out for, or `0`, meaning any process ID.

`rpid`  
*Readonly* .The process ID that detected a status change.

`rstatus`  
*Readonly*. The process exit status caused by `rpid`.

</div>
