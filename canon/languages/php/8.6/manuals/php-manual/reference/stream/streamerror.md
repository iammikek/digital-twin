<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamerror.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A StreamError object describes a single error reported by a stream operation. Instances are created by PHP and are returned by `stream_last_errors` and StreamException::getErrors, and passed to the [`error_handler`](#context.stream.error-handler) stream context option.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

StreamError

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

StreamErrorCode

</div>

<div data-wrapper="1" role="class">

code

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

message

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

wrapperName

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

severity

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

terminating

</div>

# Properties

<div data-wrapper="1" role="class">

`code`  
The StreamErrorCode case identifying the kind of error.

`message`  
The error message. This is the text of the diagnostic that is emitted with `StreamErrorMode::Error`, without the function name prefix.

`wrapperName`  
The name of the stream wrapper that reported the error, for example `plainfile` for local files.

`severity`  
The level the error is reported with in `StreamErrorMode::Error` mode, as one of the [`E_*`](#errorfunc.constants.errorlevels) constants, such as `E_WARNING` or `E_NOTICE`.

`terminating`  
`true` if the error ended the operation and throws a StreamException in `StreamErrorMode::Exception` mode, `false` otherwise.

</div>

# See Also

<div data-wrapper="1" role="class">

stream_last_errors

</div>

<div data-wrapper="1" role="class">

StreamException::getErrors

</div>
