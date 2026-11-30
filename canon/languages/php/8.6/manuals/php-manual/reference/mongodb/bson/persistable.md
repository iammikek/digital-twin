<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/persistable.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Classes may implement this interface to take advantage of automatic ODM (object document mapping) behavior in the extension. During serialization, the extension will inject a \_\_pclass property containing the PHP class name into the data returned by `MongoDB\BSON\Serializable::bsonSerialize`. During unserialization, the same \_\_pclass property will then be used to infer the PHP class (independent of any [type map](#mongodb.persistence.typemaps) configuration) to be constructed before `MongoDB\BSON\Unserializable::bsonUnserialize` is invoked. See [???](#mongodb.persistence) for additional information.

</div>

> [!NOTE]
> Even if `MongoDB\BSON\Serializable::bsonSerialize` would return a sequential array, injection of the \_\_pclass property will cause the object to be serialized as a BSON document.

# Interface synopsis

<div data-wrapper="1" role="class">

MongoDB\BSON\Persistable

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Persistable

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Unserializable

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Serializable

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>
