<!-- Source: PHP Documentation, php/doc-en, reference/ev/evwatcher.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`EvWatcher` is a base class for all watchers( `EvCheck`, `EvChild` etc.). Since `EvWatcher` 's constructor is abstract, one can't(and don't need to) create EvWatcher objects directly.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EvWatcher

</div>

<div data-wrapper="1" role="class">

abstract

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

is_active

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

data

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

is_pending

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

priority

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`is_active`  
*Readonly*. `true` if the watcher is active. `false` otherwise.

`data`  
User custom data associated with the watcher

`is_pending`  
*Readonly* .`true` if the watcher is pending, i.e. it has outstanding events, but its callback has not yet been invoked. `false` otherwise. As long, as a watcher is pending(but not active), one must *not* change its priority.

`priority`  
`int` between `Ev::MINPRI` and `Ev::MAXPRI`. Pending watchers with higher priority will be invoked before watchers with lower priority, but priority will not keep watchers from being executed(except for `EvIdle` watchers). `EvIdle` watchers provide functionality to suppress invocation when higher priority events are pending.

</div>
