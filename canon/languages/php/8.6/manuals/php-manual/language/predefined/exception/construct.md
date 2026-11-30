<!-- Source: PHP Documentation, php/doc-en, language/predefined/exception/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Exception::\_\_construct

Construct the exception

# Description

<div data-wrapper="1" role="Exception">

public

</div>

<div data-wrapper="1" role="Exception">

Exception::\_\_construct

</div>

<div data-wrapper="1" role="Exception">

string

</div>

<div data-wrapper="1" role="Exception">

message

</div>

<div data-wrapper="1" role="Exception">

""

</div>

<div data-wrapper="1" role="Exception">

int

</div>

<div data-wrapper="1" role="Exception">

code

</div>

<div data-wrapper="1" role="Exception">

0

</div>

<div data-wrapper="1" role="Exception">

Throwable

</div>

<div data-wrapper="1" role="Exception">

null

</div>

<div data-wrapper="1" role="Exception">

previous

</div>

<div data-wrapper="1" role="Exception">

null

</div>

Constructs the Exception.

# Parameters

`message`  
The Exception message to throw.

`code`  
The Exception code.

`previous`  
The previous exception used for the exception chaining.

> [!NOTE]
> Calling the constructor of class Exception from a subclass ignores the default arguments, if the properties \$code and \$message are already set.

# Notes

> [!NOTE]
> The `message` is *NOT* binary safe.
