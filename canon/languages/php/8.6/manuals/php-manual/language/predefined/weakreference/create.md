<!-- Source: PHP Documentation, php/doc-en, language/predefined/weakreference/create.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

WeakReference::create

Create a new weak reference

# Description

    WeakReference WeakReference::create(object $object)

Creates a new `WeakReference`.

# Parameters

`object`  
The object to be weakly referenced.

# Return Values

Returns a new `WeakReference`, or the existing instance if there was already a `WeakReference` to the same object.
