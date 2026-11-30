<!-- Source: PHP Documentation, php/doc-en, reference/com/variant/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

variant::\_\_construct

variant class constructor

# Description

<div data-wrapper="1" role="variant">

public

</div>

<div data-wrapper="1" role="variant">

variant::\_\_construct

</div>

<div data-wrapper="1" role="variant">

mixed

</div>

<div data-wrapper="1" role="variant">

value

</div>

<div data-wrapper="1" role="variant">

null

</div>

<div data-wrapper="1" role="variant">

int

</div>

<div data-wrapper="1" role="variant">

type

</div>

<div data-wrapper="1" role="variant">

VT_EMPTY

</div>

<div data-wrapper="1" role="variant">

int

</div>

<div data-wrapper="1" role="variant">

codepage

</div>

<div data-wrapper="1" role="variant">

CP_ACP

</div>

Constructs a new variant object.

# Parameters

`value`  
Initial value. If omitted, or set to `null` an VT_EMPTY object is created.

`type`  
Specifies the content type of the variant object. Possible values are one of the `VT_*` [???](#com.constants).

PHP can detect parameters passed by reference automatically; they do not even need to be passed as variant objects.

Consult the MSDN library for additional information on the VARIANT type.

`codepage`  
Specifies the codepage that is used to convert strings to unicode. See the parameter of the same name in the [???](#class.com) class for more information.
