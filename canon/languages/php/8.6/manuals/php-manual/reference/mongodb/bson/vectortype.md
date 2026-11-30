<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/bson/vectortype.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="enum">

The MongoDB\BSON\VectorType enum is used to specify the type of vector data stored in a `MongoDB\BSON\Binary` with subtype `MongoDB\BSON\Binary::TYPE_VECTOR`.

</div>

# Enum synopsis

<div data-wrapper="1" role="enum">

MongoDB\BSON\VectorType

</div>

<div data-wrapper="1" role="enum">

Float32

</div>

<div data-wrapper="1" role="enum">

Each element in the vector is a 32-bit floating point value.

</div>

<div data-wrapper="1" role="enum">

Int8

</div>

<div data-wrapper="1" role="enum">

Each element in the vector is an 8-bit integer value.

</div>

<div data-wrapper="1" role="enum">

PackedBit

</div>

<div data-wrapper="1" role="enum">

Each element in the vector is a 1-bit value. When creating vectors of this type, you may pass either

</div>

<div data-wrapper="1" role="enum">

bool

</div>

<div data-wrapper="1" role="enum">

or 1-bit

</div>

<div data-wrapper="1" role="enum">

int

</div>

<div data-wrapper="1" role="enum">

values, i.e.

</div>

<div data-wrapper="1" role="enum">

0

</div>

<div data-wrapper="1" role="enum">

or

</div>

<div data-wrapper="1" role="enum">

1

</div>

<div data-wrapper="1" role="enum">

.

</div>
