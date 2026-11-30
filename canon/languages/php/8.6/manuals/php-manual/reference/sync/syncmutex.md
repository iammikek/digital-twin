<!-- Source: PHP Documentation, php/doc-en, reference/sync/syncmutex.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A cross-platform, native implementation of named and unnamed countable mutex objects.

</div>

<div data-wrapper="1" role="class">

A mutex is a mutual exclusion object that restricts access to a shared resource (e.g. a file) to a single instance. Countable mutexes acquire the mutex a single time and internally track the number of times the mutex is locked. The mutex is unlocked as soon as it goes out of scope or is unlocked the same number of times that it was locked.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SyncMutex

</div>

<div data-wrapper="1" role="class">

SyncMutex

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
