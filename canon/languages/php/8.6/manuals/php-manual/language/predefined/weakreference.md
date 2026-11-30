<!-- Source: PHP Documentation, php/doc-en, language/predefined/weakreference.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Weak references allow the programmer to retain a reference to an object without preventing the object from being destroyed. They are useful for implementing cache-like structures. If the original object has been destroyed, `null` will be returned when calling the WeakReference::get method. The original object will be destroyed when the [refcount](#features.gc.refcounting-basics) for it drops to zero; creating weak references does not increase the `refcount` of the object being referenced.

</div>

<div data-wrapper="1" role="class">

`WeakReference`s cannot be serialized.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

WeakReference

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# WeakReference Examples

<div id="weakreference.basic-example" class="example" role="class">

<div class="title">

Basic WeakReference Usage

</div>

```
<?php

$obj = new stdClass();
$weakref = WeakReference::create($obj);

var_dump($weakref->get());

unset($obj);

var_dump($weakref->get());

?>

     
```

    object(stdClass)#1 (0) {
    }
    NULL

         

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | The output of WeakReference::\_\_debugInfo now includes the referenced object, or `null` if the reference is no longer valid. |
