<!-- Source: PHP Documentation, php/doc-en, reference/ds/ds.hashable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Hashable is an interface which allows objects to be used as keys. It’s an alternative to `spl_object_hash`, which determines an object’s hash based on its handle: this means that two objects that are considered equal by an implicit definition would not be treated as equal because they are not the same instance.

</div>

<div data-wrapper="1" role="class">

`hash` is used to return a scalar value to be used as the object's hash value, which determines where it goes in the hash table. While this value does not have to be unique, objects which are equal must have the same hash value.

</div>

<div data-wrapper="1" role="class">

`equals` is used to determine if two objects are equal. It's guaranteed that the comparing object will be an instance of the same class as the subject.

</div>

# Interface synopsis

<div data-wrapper="1" role="class">

Ds\Hashable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
