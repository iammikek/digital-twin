<!-- Source: PHP Documentation, php/doc-en, reference/yac/yac.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

The `Yac` class is the interface to the cache. Every instance on the same host is a lightweight handle to one shared cache: all instances read and write the same entries, and creating one does no allocation beyond the handle itself.

</div>

<div data-wrapper="1" role="class">

The optional prefix passed to Yac::\_\_construct is prepended to every key, so several instances (or applications) can share one cache without their keys colliding. Besides the classic cache operations (Yac::add, Yac::set, Yac::get, Yac::delete and Yac::flush), the class provides Yac::info and Yac::dump for inspecting the cache, and overloads property access so that reading or writing an object property reads or writes a cache entry.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yac

</div>

<div data-wrapper="1" role="class">

Yac

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_prefix

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_prefix`  
The key prefix set through Yac::\_\_construct. It is prepended to every key used with the instance; no separator is inserted, so include one in the prefix when needed. The prefix may not exceed `YAC_MAX_KEY_LEN` (48) bytes.

</div>
