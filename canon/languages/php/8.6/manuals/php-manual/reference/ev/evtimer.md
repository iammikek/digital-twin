<!-- Source: PHP Documentation, php/doc-en, reference/ev/evtimer.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`EvTimer` watchers are simple relative timers that generate an event after a given time, and optionally repeating in regular intervals after that.

</div>

<div data-wrapper="1" role="class">

The timers are based on real time, that is, if one registers an event that times out after an hour and resets the system clock to *January last year*, it will still time out after(roughly) one hour. "Roughly" because detecting time jumps is hard, and some inaccuracies are unavoidable.

</div>

<div data-wrapper="1" role="class">

The callback is guaranteed to be invoked only after its timeout has passed (not at, so on systems with very low-resolution clocks this might introduce a small delay). If multiple timers become ready during the same loop iteration then the ones with earlier time-out values are invoked before ones of the same priority with later time-out values (but this is no longer true when a callback calls EvLoop::run recursively).

</div>

<div data-wrapper="1" role="class">

The timer itself will do a best-effort at avoiding drift, that is, if a timer is configured to trigger every `10` seconds, then it will normally trigger at exactly `10` second intervals. If, however, the script cannot keep up with the timer because it takes longer than those `10` seconds to do) the timer will not fire more than once per event loop iteration.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EvTimer

</div>

<div data-wrapper="1" role="class">

EvTimer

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

repeat

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

remaining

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

`repeat`  
If repeat is `0.0`, then it will automatically be stopped once the timeout is reached. If it is positive, then the timer will automatically be configured to trigger again every repeat seconds later, until stopped manually.

`remaining`  
Returns the remaining time until a timer fires. If the timer is active, then this time is relative to the current event loop time, otherwise it's the timeout value currently configured.

That is, after instantiating an `EvTimer` with an `after` value of `5.0` and `repeat` value of `7.0`, `remaining` returns `5.0`. When the timer is started and one second passes, `remaining` will return `4.0`. When the timer expires and is restarted, it will return roughly `7.0` (likely slightly less as callback invocation takes some time too), and so on.

</div>
